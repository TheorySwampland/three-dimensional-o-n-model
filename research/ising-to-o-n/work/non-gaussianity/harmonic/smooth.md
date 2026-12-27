# 真磁报告在增长精度下的 Hermite 展开

**研究推导，待复核。** 用[次数成比例的增益](crowd.md)处理可见的 Hermite 次数。更高次数先在双倍精度用[匹配正矩](intensity.md)，再以复时间的高斯平滑消去。平滑要在时间的对数坐标上作，才容许精度接近磁亏损的对数平方。

## 设定及结论

三维最近邻零场单位球面、固定有限整数 $N\ge3$，偶周期磁化率端点先取该温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录，用[整盒磁列](crowd.md#结论) $Y,A,v,\eta,L=\log(1/\eta)$。取确定实或复色窗 $F$，$|F_i|\le C_0 v_i$，颜色及符号可逐格独立变化。以下所有向量二次式都用转置。读出
$$
    X_t=\sqrt t\,Y+\xi,\qquad
    \Sigma_t=I+t A,\qquad W_t=\Sigma_t^{-1/2}X_t ,
$$
其中 $\xi$ 为独立标准高斯。用 $P_t$ 表 $W_t$ 的真实分布，$\gamma$ 表同维标准高斯，$L_t=dP_t/d\gamma$。定义
$$
 \begin{aligned}
   H_t&=F^\top Y-\sqrt t\,(A F)^\top\xi,\qquad
        Q_t=F^\top A F+t(AF)^\top A F,\\
   l_F(z)&=\mathbb E e^{z F^\top Y-z^2 F^\top A F/2},\\
   E_{t,k}(W_t)&=L_t(W_t)\left.\partial_z^k\right|_0
           \left(\mathbb E[e^{z H_t-z^2 Q_t/2}\mid W_t]-l_F(z)\right)
                    \qquad(k\ge1),\\
   E_{t,0}(W_t)&=L_t(W_t)-1 .
 \end{aligned}
$$
在下述结论中，$t$ 上限可用同一常数 $c_0>0$，不依赖 $k$。设
$$
              1\le t\le c_0\left(\frac L{\log(2+L)}\right)^2 .
                                                                    \tag{1}
$$
则对每个固定 $k\ge0$，存在 $a_k>0$ 使
$$
 \boxed{\qquad
     E_{t,k}=P_{t,k}+R_{t,k},\qquad
      \|P_{t,k}\|_{L^{\eta^{-a_k}}(\gamma)}
                    \le C_k\eta^{k+a_k},\quad
      \|R_{t,k}\|_{L^1(\gamma)}\le e^{-\eta^{-a_k}} .
       \qquad}                                                      \tag{2}
$$
$P_{t,k}$ 为 Hermite 多项式的有限和，字母带两个下标时只表示该多项式。特别缩小 $a_0$ 后
$$
 \boxed{\quad
      P_t(|L_t-1|>\eta^{a_0})+\gamma(|L_t-1|>\eta^{a_0})
                                 \le e^{-\eta^{-a_0}} .
       \quad}                                                       \tag{3}
$$
的确按 (2) 先在 $\gamma$ 下取尾，真实概率另外只需在尾部对 $L_t$ 积分，仍用 (2) 即可。这里不主张全密度的二阶矩逼近。

## 小于截断次数

记 $\mathcal H_j$ 为标准高斯 Hermite 张量。$E_{t,k}$ 的零阶系数为零。对 $j\ge1$，
$$
 \mathbb E_\gamma[E_{t,k}\mathcal H_j]
      =D_t^{\otimes j}\left(
         T_{k+j}[F^{[k]},\cdot^{[j]}]
              -\mathbf1_{\{k\ge1\}}l_F^{(k)}(0)T_j
                      \right),\qquad
                 D_t=\sqrt t\,\Sigma_t^{-1/2}.
                                                                    \tag{4}
$$
这里 $T_l$ 为原场按 $A$ 排序的 Wick 期望。直接在
$\mathbb E\exp\{z H_t-z^2Q_t/2+u^\top W_t-|u|^2/2\}$ 积掉 $\xi$，得到原场取 $zF+D_t^\top u$ 的 Wick 母函数。再求导就是 (4)。每个格距的真实信号有界，白化后高斯卷积核协方差不超过一，故各个函数都在 $L^2(\gamma)$，不要求其中范数一致。

令 $J=\lfloor\eta^{-b}/2\rfloor$，$b>0$ 取[次数界 (1)](crowd.md#结论)中次数上限的指数。$P_{t,k}$ 取 $E_{t,k}$ 到 $J$ 次的正交投影，余项为 $R_{t,k}$。对 $j\le J$，[带固定标记的次数界 (2)](crowd.md#结论)给括号内的范数上界 $C_k\sqrt{j!}\,\eta^{k+b_k j}$，其中 $b_k>0$。这里用到 $l_F^{(k)}(0)=O_k(\eta^k)$。由高斯超收缩，对 $p\ge2$，
$$
       \|P_{t,k}\|_p
           \le C_k\eta^k\sum_{j=1}^J
                      \big(\sqrt{(p-1)t}\,\eta^{b_k}\big)^j .
$$
对 $t$ 至 (1) 上界的两倍，取 $p=\eta^{-b_k/2}$ 即得 (2) 首项，允许缩小幂。

## 复时间的扇形

令 $\mathcal P_s$ 为标准高斯上的 Ornstein–Uhlenbeck 算子，第 $j$ 阶乘 $e^{-js}$。若 $1<q\le 3/2$，$0<s\le1/2$，且 $f$ 的总次数小于 $J$ 的投影全为零，则
$$
  \boxed{\quad
     \|\mathcal P_s f\|_q\le e^{-J\theta}\|f\|_q,\qquad
     \theta=\exp\left\{-\frac C{\sqrt{q-1}}
              \log\frac{2+\log(1/(q-1))}{s}\right\}.
       \quad}                                                       \tag{5}
$$
在多项式上由[高斯分部积分](precision.md#复时间的高斯平滑)，$\mathcal P_z$ 在扇形 $|\arg z|\le\alpha=c\sqrt{q-1}$ 是 $L^q$ 收缩。确实只需
$\tan\alpha\,(2-q)<2\sqrt{q-1}$。另令 $S=1+\tfrac12\log(1/(q-1))$。在 $\Re z\ge S$，先用超收缩进 $L^2$，再按各阶读出
$\|\mathcal P_z f\|_q\le e^{-J}\|f\|_q$。

作 $z=e^w$。在矩形
$$
      \log(s/2)\le\Re w\le\log(2S),\qquad |\Im w|\le\alpha
$$
上，$\log(\|\mathcal P_{e^w}f\|_q/\|f\|_q)$ 非正，右边至多 $-J$。取 $a=\pi/(2\alpha)$，将此函数加上
$$
     J\,\frac{\sinh(a(\Re w-\log(s/2)))\cos(a\Im w)}
                         {\sinh(a\log(4S/s))}.
$$
由最大值原理仍非正，在 $w=\log s$ 时该分式至少为 (5) 的 $\theta$，放大数值常数 $C$ 即可。一般的 $f$ 由多项式逼近，先减去有限多个低阶投影。

## 双倍精度的余项

取 $q=1+c_1/t$，$0<c_1<1/2$ 足够小。由[匹配报告的正矩 (1)](intensity.md#结论)有
$$
             \int L_{2t}^{2q-1}\,d\gamma\le e^{C t^\rho}.
$$
这里不预给真面。主特征值单位与磁轴值单位之比一致有界，故只需改精度常数。又 $H_{2t}$ 的每个固定阶矩开根至多 $C_k(1+t)^{1/2}$，直接用实色磁矩及独立噪声。于是
$$
       \|E_{2t,k}\|_q+\|R_{2t,k}\|_q
                         \le C_k(1+t)^{k/2}e^{C t^\rho}.
$$
对 $E_{2t,k}$，在真实联合律对 $L_{2t}^{q-1}$ 及相应的 $q$ 次幂作 Cauchy，再用条件 Jensen。对余项还用上述有限和的估计。

由 (4) 和各阶正交性，$R_{t,k}$ 是 $R_{2t,k}$ 经过高斯平滑的结果，单腿乘子为
$$
                  D_tD_{2t}^{-1}
                =2^{-1/2}\Sigma_t^{-1/2}\Sigma_{2t}^{1/2}.
$$
最大本征值平方不超过 $1-1/(2+2t)$，因为 $\|A\|_{\rm op}=1$。故可先作 $s=1/(4+4t)$ 的 $\mathcal P_s$，余下各向不同的平滑在 $L^q$ 下仍为收缩。由 (5) 得
$$
    \|R_{t,k}\|_1
      \le C_k(1+t)^{k/2}
              \exp\left\{C t^\rho
                      -J e^{-C\sqrt t\log(2+t)}\right\}.
$$
(1) 中的 $c_0$ 取到使 $C\sqrt t\log(2+t)\le b L/3$。此时 $J e^{-C\sqrt t\log(2+t)}$ 至少为 $\eta^{-b/2}$，吸收前面全部代价。这完成 (2)。

## 在真实律下除回

对每个固定 $k\ge1,\ 1\le p<\infty$，有某个 $a_k'>0$ 使
$$
       \boxed{\quad
       \left\|\left.\partial_z^k\right|_0
          \left(\mathbb E[e^{z H_t-z^2 Q_t/2}\mid W_t]-l_F(z)\right)
                      \right\|_{L^p(P_t)}
                          \lesssim_{p,k}\eta^{k+a_k'}.
         \quad}                                                     \tag{6}
$$
确实真实记录下整个差的 $2p$ 阶范数至多 $C_{p,k}(1+t)^{k/2}$。在 $L_t<1/2$ 上直接用 (3)。在补集上，$P_{t,k}/L_t$ 的 $2p$ 阶范数按 (2) 即有 $C_{p,k}\eta^{k+a_k}$ 界。此处 $R_{t,k}/L_t$ 的一次范数由 (2) 至多 $e^{-\eta^{-a_k}}$，其 $2p$ 阶范数由整个差及有限和两者控制。插值即可，$a_k'$ 可不随固定的 $p$ 变化。
