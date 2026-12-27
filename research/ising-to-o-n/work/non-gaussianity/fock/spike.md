# 首达时当前余图的整张二点差

**研究推导，待复核。** 取[首达全部行](linear.md#把真面的平方界用于全部报告)的三维零场最近邻单位球面、任意固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 原温度周期热力学极限、W 和 $3/2<\rho<2$ 的宽二荷纪录共同子列。这里把[任意前缀的秩一方向](../spur/direction.md#结论)在真首达时提高到格点矩阵的 Hilbert–Schmidt 范数，不要求窗逐点受终窗支配。

## 结论

从开负侧非负非零光滑紧支 $w$ 出发，以 $h=\theta w$ 为终窗，按真实普通桥的归一概率读到首次踏上零面的入步。记 $\omega$ 为此前全部报告，$y$ 为入点，$q$ 是**此时**的余表，尚未付出 $y$ 的本次停留。端腿均含相应实际半径。用 $X=\sqrt{2/g_R}\,s$ 的磁单位，位置除以 $R$。在包含 $h$ 的支撑、闭包在开正侧 $H$ 的固定有界盒 $D$ 上，用 $d\lambda_R=R^{-3}$ 倍计数测度。记
$$
   V(i,j)=\langle X^e_i X^e_j\rangle_q,\qquad
   G_R(i,j)=\langle X^e_i X^e_j\rangle_{\mathbf1},\qquad
   \ell_i=\frac{V(y,i)}{V(y,h)} .
$$
函数槽以 $\lambda_R$ 积分。于是 $\ell(h)=1$，$V(y,h)>0$ 在所用报告下几乎处处。令
$$
             a=V(h,h)-G_R(h,h).
$$
则依概率
$$
   \boxed{\qquad
       \|V-G_R-a\,\ell\otimes\ell\|_{L^2(\lambda_R^2)}\longrightarrow0,
       \qquad -o_{\mathbb P}(1)\le a\le
                    (2/N)G_R(h,h)+o_{\mathbb P}(1).
        \qquad}                                                      \tag{1}
$$
三、四分量有 $a=o_{\mathbb P}(1)$。另有 $\|\ell\|_{L^2(\lambda_R)}=O_{\mathbb P}(1)$。因此可以在给出真首达前缀后对整个格点二点差任选平方和有界的测试矩阵。没有声称任一格点处照此读得相对误差。

$a$ 的界由[只能漏掉一个首根 (1)](../spur/single.md#任意分量只可能漏掉一个首根)在 $h$ 按初图方差归一后给出，W 保证同窗亏损趋零。三、四分量用[首根缺口 (2)](../spur/lock.md#单腿交错的首根缺口与所有前缀的亏损)。$\ell$ 正是[首达行](register.md#格点的行)的密度，故
$$
     E_{w,h}\|\ell\|_2^2
           \le G_R(w,h)^{-1}\int_D G_R(i,\theta i)\,d\lambda_R(i)
           \le C_D .
                                                                    \tag{2}
$$
这里每枚格点用一根单位质量的磁腿。$\ell(h)=1$ 另给 $\|\ell\|_2\ge1/\|h\|_2$。

## 三阶消去和指定配对

记 $R_q(y,i;j,k)$ 是在当前图上指定接成 $y\to i$ 与 $j\to k$ 的共表质量。令
$$
       T(i,j,k)=\frac{R_q(y,i;j,k)}{V(y,h)}
                         -\ell_i G_R(j,k).
$$
则
$$
                       E_{w,h}\|T\|_{L^2(\lambda_R^3)}^2\to0 .       \tag{3}
$$
取活动色 $e$，另取一根正交实色 $c$。对 $X_i^e X_j^c X_k^c$ 用[首达行的拼接 (3)](linear.md#先让所有终窗落在镜像窗内)，活动腿只能接到 $i$，余下两腿在整条指定桥的末图配对。给定报告后，分母正是接到 $h$ 的质量。于是第一项恰为该磁词的报告行，同色边扣除项正是第二项。定格距下可先对每枚点腿操作，未动侧起始半径为一。将格点权放回 (3)，正是[全部 Wick 行 (2)](linear.md#把真面的平方界用于全部报告)的 $k=3$，只差归一的 $G_R(w,h)$。

所有当前图恒等式可先在有限偶周期及前缀有限截断上使用。给出任一有限前缀以后，余表只改变有限区域，当前图的有限支撑矩按局部改权取极限。指定接法也可用两色物理矩。再由首达预测的二阶收缩放开截断，或先对归一概率下有界检验取极限。

## 每一列的负特征值

在 $L^2(\lambda_R)$ 中记
$$
     H=V-G_R,\qquad H_j=H(j,\cdot),\qquad
       E_j(i,k)=\tfrac12\big[T(i,j,k)+T(k,j,i)\big].
$$
以 $u\odot v=(u\otimes v+v\otimes u)/2$ 记对称积。按[两根非负起腿的正半定性 (2)](../schur/gram.md#何处确实半正定)，起腿固定为 $y,j$ 后，有
$$
                      \ell\odot H_j-E_j\succeq0 .                   \tag{4}
$$
确实代入后初图的两项抵消，余下就是该处 $D_{yj}$ 除以 $V(y,h)$。这里允许作用在任意有号格点窗上。

令 $u=\ell/\|\ell\|_2$，$b_j=\langle u,H_j\rangle$。对称秩二算子 $\ell\odot H_j$ 的负部算子范数为 $\|\ell\|_2(\|H_j\|_2-b_j)/2$。故由 (4)，
$$
     \delta:=\big\|\,\|H_j\|_2-b_j\,\big\|_{L^2(d\lambda_R(j))}
                         \le 2\|h\|_2\|T\|_{L^2(\lambda_R^3)}
                           =o_{\mathbb P}(1).
$$
把 $M=\|H\|_{\rm HS}$ 暂时作为未知量。逐列投影后，
$$
    \|H(I-u\otimes u)\|_{\rm HS}^2
         =\int(\|H_j\|_2^2-b_j^2)\,d\lambda_R(j)
                         \le2\delta M .
$$
由对称性同样控制另一侧。以 $c=\langle u,Hu\rangle$ 得
$$
                  \|H-c\,u\otimes u\|_{\rm HS}\le2\sqrt{2\delta M}.
                                                                    \tag{5}
$$
用 $h$ 两侧测试，$\langle u,h\rangle=1/\|\ell\|_2$，故
$$
        |c-a\|\ell\|_2^2|
              \le2\|\ell\|_2^2\|h\|_2^2\sqrt{2\delta M}.
$$
由 (2) 和 $a$ 的紧性，把最后两式代入 $M\le |c|+2\sqrt{2\delta M}$，即有 $M=O_{\mathbb P}(1)$。再代一次得 (1)。

## 当前磁矩的统一上界

以计数测度对 $U_i=R^{-3/2}X_i$ 取全部颜色，当前协方差记作 $A_q$，初图协方差记作 $A$。由 (1)，任给 $\epsilon>0$，存在 $C_\epsilon$ 使以概率至少 $1-\epsilon$，所有整数 $k\ge0$ 同时有
$$
            \left\|\left\langle{:}U^{\otimes k}{:}_A
                                        \right\rangle_q\right\|_{\rm HS}^2
                                  \le k! C_\epsilon^k .             \tag{6}
$$
确实用[共同锥坐标](cumulant.md#全部颜色用同一个锥)，令复变量中的时间分量为 $-\mathrm i X^1$，横向为实。当前图仍是实稳定输入，协方差是初图协方差加平方可和误差，故用[有平方可和误差的 Wick 估计 (1)](../forecast/weight.md#结论)先按 $A_q$ 排序。再按[中心与协方差的更换](../forecast/signal.md#允许有限枚插入)，生成式乘 $\exp(z^\top(A_q-A)z/2)$ 换到初图排序，只用 $\|A_q-A\|_{\rm HS}=O_{\mathbb P}(1)$。这一步没有用初图本身的二点平方和有界。
