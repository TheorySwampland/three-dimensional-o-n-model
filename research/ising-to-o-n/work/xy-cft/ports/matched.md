# 整张半阶报告在同协方差高斯上的相对熵

**原格推导，待复核。** 采用[分档响应](basis.md)的 W、H 和全部记号。将一整张加性高斯报告同**保留原始信号二点**的高斯实验比较，仍可取每档强度的 $p>3$ 次幂。关键是空间正则性所扣掉的是实际报告的确定线性函数，故可对接同协方差高斯的条件均值。这里保留任意位置的真外端，按其原边缘平均，不要求单盒 (P)。

## 已有表、追加表及参考

在 $\Lambda$ 上先读 $Y=B s+Z$，再读 $V=L s+Z'$，两份标准高斯噪声独立。$T,D$ 是远端的任意私有资料，允许完整真记录，距 $\Lambda$ 至少 $cR$。参考用中心高斯 $s^{\rm G}$ 代替 $s$，保持
$$
       E\,s^{\rm G}_i(s^{\rm G}_j)^{\mathsf T}
                          =\tfrac12 G(i-j)I_2 .
$$
两份报告都使用**同一份** $s^{\rm G}$，得到 $\mathcal G_{Y,V}$，以 $\mathcal G_{V\mid Y}$ 记其条件核。定义
$$
 \mathcal D(V\mid T,D,Y)
       =D_{\rm KL}\!\left(P_{T,D,Y,V}\ \big\Vert\
                         P_{T,D,Y}\mathcal G_{V\mid Y}\right).
$$
旧表的取值按真实律，参考条件核不另读 $T,D$。故
$$
 \mathcal D(V\mid T,D,Y)
       = I(T,D:V\mid Y)+D_{\rm KL}\!\left(P_{Y,V}\ \big\Vert\
                                              P_Y\mathcal G_{V\mid Y}\right).
$$

使 $B^{\mathsf T}B\preceq C_0 v I/\chi_h$，
$L^{\mathsf T}L\preceq C_0 u(1-P_h)/\chi_h$，其中
$0\le u\le v\le C_1$，$v\ge\chi_h/\chi_R$。则对于[分档指数](basis.md#一次新增报告的信息) $p=(3+2\sigma)/(3-2\delta)>3$，
$$
        \boxed{\quad
         \mathcal D(V\mid T,D,Y)\le C (R/h)^3 u v^{p-1}.
               \quad}                                              \tag{1}
$$
若 $h\asymp R$，可以将 $1-P_h$ 换成恒等。$u=v$ 时每个体积胞只付 $u^p$。这里要求按信号矩阵的二次型支配，未要求某一固定选择的行有界或支撑互离。

## 一份带外端的线性近似

先取任意一张实际高斯表 $X=M s+\xi$，$\|M\|_{\rm op}\le C/\sqrt{\chi_r}$，其中 $h\le r\le R$。令 $m=E[s\mid T,D,X]$。存在只用 $X$ 的确定线性函数 $JX$ 满足
$$
       E\|(1-P_h)(m-JX)\|_2^2\le C R^3 g_r^2(h/r)^{2\sigma}.
                                                                    \tag{2}
$$
这一步只须在[分档响应 (5)](basis.md#整表回归以后再作局部估计)的推导中保留一份回归。具体写 $b=1/\sqrt{\chi_r}$，$M=bA$，$a\ge\max(1,\|A\|_{\rm op})$ 固定。每个小盒所分配的输出位置取
$$
          (JX)_i=\tfrac b2\sum_{j\in Q_{2r_0}(x)}
                              G(i-j) [A^{\mathsf T}X]_j .
$$
用[线性表回归 (7)](derivative.md#两个推广)，$m-JX$ 由一份有正则性的余项加上 $b^2G w/2$ 在该小盒的截断构成，$w=(a^2 I-A^{\mathsf T}A)m$。与两份回归相减时一样，$E\|m\|_2^2$ 在所有扩展位置上至多 $C R^3g_r^2$。对卷积用[仿射投影后的二点矩阵 (3)](basis.md#仿射投影后的二点矩阵)，得到 (2)。$h\asymp r$ 时直接取 $J=0$。

## 真实预测和高斯预测的差

取 $r$ 使 $\chi_r\asymp\chi_h/v$，和分档证明一样对 $v\ge1$ 取 $r=h$。在给定 $T,D,Y$ 后按
$$
                  dV_t=L s\,dt+dW_t,\qquad 0\le t\le1
$$
读第二份报告。$m_t$ 是给定 $T,D,Y,V_t$ 后的真实自旋预测，$m_t^{\rm G}$ 是在高斯参考中用同一对 $Y,V_t$ 的自旋预测。则
$$
         \mathcal D(V\mid T,D,Y)=\tfrac12\int_0^1
                  E\|L(m_t-m_t^{\rm G})\|_2^2\,dt .                 \tag{3}
$$
确实，给定 $T,D,Y$ 的路径相对纯 Brownian 参考的密度是
$$
            E[\exp(V_t\cdot Ls-t\|Ls\|^2/2)\mid T,D,Y],
$$
条件期望在这里固定 $V_t$ 的数值。高斯参考同样用其给定 $Y$ 的预测律。对两个对数之差用 Itô 公式，真实创新下的漂移正是 (3) 的被积项乘 $1/2$。每张有限表的真实信号有界，高斯预测为系数在闭时间区间内有界的线性函数，故鞅部分均值为零。两密度只看终值，所以得到的是终值相对熵。

在 $t>0$ 对合并的标准噪声表 $X=(Y,V_t/\sqrt t)$ 使用 (2)。参考的 $L m_t^{\rm G}$ 是 $Ls$ 对 $X$ 的最优线性预测，因为其系数只用二点。在真实联合律下，
$$
        E[(m_t-m_t^{\rm G})X^{\mathsf T}]
                  = E[s X^{\mathsf T}]- E[m_t^{\rm G}X^{\mathsf T}]=0 .
$$
这一恒等式已对外端平均。因而 (2) 中该表的 $J$ 给
$$
       E\|L(m_t-m_t^{\rm G})\|^2
             \le E\|L(m_t-JX)\|^2
             \le C (u/\chi_h) R^3 g_r^2 (h/r)^{2\sigma}.
$$
代回 (3) 并用[两尺度界 (1)](basis.md#尺度和线性表)即得 (1)。

## 多档同时使用

在[二进分档](rough.md#三维分档表可同时增读)中，设旧表精度算子至多 $C/\chi_R$，每档独立给精度 $u_hQ_h/\chi_h$。先读所有 $h>H_0$ 的报告，连同旧表记为 $Y_*$，余下各档合为 $V_*$。若 $u_h\le C(h/R)^\alpha$，$3/p<\alpha\le1$，则
$$
             \mathcal D(V_*\mid T,D,Y_*)
                             \le C(H_0/R)^{p\alpha-3}.             \tag{4}
$$
这是从粗到细使用 (1) 及相对熵链式法则。所有层的高斯参考是同一场 $s^{\rm G}$，正好在每个前缀有 (3) 所用的线性预测。

特别地，若 $V$ 为任意一张满足[半阶形式 (1)](rough.md)的表，即
$$
       L^{\mathsf T}L\preceq C R^{-1}\sqrt{-\Delta_{\rm lat}}
                                  +C R^{-2} I
$$
在 $\Lambda$ 上作压缩，则有
$$
          \boxed{\qquad
                \mathcal D(V\mid T,D,Y)\le C R^{-\epsilon}.
                 \qquad}                                           \tag{5}
$$
用[全部档的较小强度 (4)](rough.md#三维分档表可同时增读)求和即可。在弱于整张多档表的任意线性表上，实际和高斯两个实验都用同一个收缩和新的独立噪声作降级，故条件相对熵只减小。若旧表为空，这说明整个 $V$ 在保留两端真角的联合律中可换成一份**独立的同协方差高斯**，全表总变差有严格幂降。旧表不空时，须保留参考中 $V$ 对 $Y$ 的线性预测。没有把同协方差高斯换成纯噪声。

此处 (4)、(5) 对旧表只允许固定磁化率单位的精度。关于更高旧精度的[全对数积分](log.md)目前只用了终端信息，未把它的上界直接用于高斯相对熵。
