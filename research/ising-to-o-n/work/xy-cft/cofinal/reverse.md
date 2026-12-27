# 正距量子片上的反向相对熵及小概率上盖

**研究推导，待复核。** 三维最近邻自由 XY 任一伸缩不动磁聚点，采用完整物理网，无磁网完备要求。取两个有严格正距的有界开片，代数为 $M,N$。一侧是整外部时可先用真反演，见[共同有界图](../membrane/effect.md#将全部表放进同一个盘)。记 $\pi:M\bar\otimes N\longrightarrow M\vee N$ 为乘积，$f$ 为联合真空态，$g$ 为真空两边缘的乘积。以下常数在固定几何上对所有场共同适用。

## 结论

对任意 $0<\beta<1/6$ 存在 $C,c>0$，使任意正收缩 $E\in M\bar\otimes N$ 满足
$$
   \boxed{\qquad
        g(E)\le C\exp\big\{-c\,(\log(1/f(E)))^\beta\big\}.
       \qquad}                                                       \tag{1}
$$
在 $f(E)=0$ 时读作零。这个估计允许先在两侧作任意正规量子输出。将 $g$ 的标准向量记为 $\xi_g$，还有
$$
   \boxed{\qquad
      \|\mathbf1_{\{-\log\Delta_{f,g}\ge T\}}\xi_g\|^2
                  \le C e^{-c T^\beta}
                    \quad (T\ge0).
       \qquad}                                                       \tag{2}
$$
特别有**反向**相对熵 $D(g\Vert f)<\infty$，$|\log\Delta_{f,g}|$ 对 $g$ 的全部固定阶矩有共同上界。这里说的是对数矩，不声称有任何固定正幂的逆密度上界。

## 真空系数一致的局部交换

先平移伸缩，使两片紧含于单位盘，选共同稍大的开片 $M_+,N_+$，仍有严格正距且紧含于该盘。可先各取有限个小圆盘的并，使交点横截且无三圆共点。允许片有多个分量和孔。由[正距规范酉](split.md#一只小窗的规范酉)，有酉
$$
          W:\mathcal H\longrightarrow\mathcal H\otimes\mathcal H,
     \qquad WXYW^*=X\otimes Y,\quad W\Omega=\eta,
                      \quad X\in M_+,\ Y\in N_+ .
$$
$\eta$ 是较大两片联合态在独立表示中的标准向量。确实两端是因子且有正隙，乘法为正规同构，两者及其并都有循环分离真空。单片为空则结论直接成立。置 $o=\Omega\otimes\Omega$。有
$$
                       |\langle o,\eta\rangle|
                       \ge e^{-I(M_+:N_+)/2}\ge c_0>0 .
$$
因标准正锥上的配对为联合态标准向量上相对模算子平方根的均值，第一步是 Jensen 不等式。第二步由[正距信息上界](first.md#正离物理片给出统一产品上盖)。
在 $\mathcal H\otimes\mathcal H$ 上，以 $W\otimes W$ 将两份真空展开到四槽，交换第二、第四槽后撤去这两个 $W$，记酉为 $V_0$。有
$$
     V_0(XY\otimes1)=(X\otimes Y)V_0,\qquad
     \langle o,V_0 o\rangle=\operatorname{Tr}\rho_\eta^2\ge c_0^4,
$$
$\rho_\eta$ 为 $\eta$ 的第二槽边缘。末式因最大 Schmidt 系数至少是同单位乘积向量 $o$ 的配对绝对值。这里不要求 $V_0$ 保持任何能量域。

按[平滑的局部交换](../pairsector/swap.md#一枚平滑的局部交换算子)，置 $D_\otimes=D\otimes1+1\otimes D$，$D$ 为物理径向能量。取 $\gamma=6\beta<1$。用固定的足够小实时间 Gevrey 阶 $1/\gamma$ 的非负单位质量窗平均
$e^{itD_\otimes}V_0 e^{-itD_\otimes}$，得收缩 $V$，写 $V_t=e^{itD_\otimes}V e^{-itD_\otimes}$。仍有
$$
   E V_t=V_t(\pi(E)\otimes1)\quad(|t|<t_*),\qquad
   y:=\langle o,VV^*o\rangle\ge c_0^8 .
$$
这是因为每份原片在共同小时间段内移动后仍支在其扩大片内，有界联合读数由正规性取得。另由平均窗的 Fourier 下降，
$$
            \|\mathbf1_{D_\otimes>L}V_t^*o\|\le C e^{-cL^\gamma}.
                                                                    \tag{3}
$$

## 在外部控制所有低带输入

记 $p=f(E)$。对任意 $D\le L$ 的单位向量 $w$，由[盘外定量制备 (1)](../membrane/cycle.md#连同高带误差一起估计)取 $k=\lceil 2(L+1)\rceil$ 和 $Z$，其属单位盘的对易子。因 $Z$ 与 $\pi(E)$ 对易，有
$$
       \|\pi(E)^{1/2}w\|
             \le \|Z\|\sqrt p+\|w-Z\Omega\|
             \le e^{C(1+L)^3}\sqrt p+ e^{-k^2}.
$$
这直接是 $\pi(E)^{1/2}$ 限在 $D\le L$ 上的算子范数界。张量恒等后**不收维数**。故在 $|t|<t_*$，
$$
 \begin{aligned}
       F(t)&=\langle o,E e^{itD_\otimes}VV^*o\rangle\\
           &=\|(\pi(E)^{1/2}\otimes1)V_t^*o\|^2\\
           &\le C\left(e^{C(1+L)^3}p + e^{-cL^\gamma}\right).
 \end{aligned}
$$
取 $L$ 为 $R^{1/3}$ 的充分小固定倍数，$R=\log(1/p)$ 充分大，得 $|F(t)|\le C\exp(-c R^{\gamma/3})$。

$F$ 在上半平面全纯，模至多一。实段 $(-t_*,t_*)$ 在 $iT$ 处的调和测度至少为 $c_1/T$，$T\ge1$，于是
$$
         |F(iT)|\le C\exp(-c R^{\gamma/3}/T).
$$
真空以上有[共同正谱隙](../screening/low.md#结论)，故
$|F(iT)-y g(E)|\le e^{-c_2T}$。取 $T=R^{\gamma/6}$ 即得 (1)。$p=0$ 时直接先让 $L$ 趋于无穷。正规量子输出的正收缩拉回仍为正收缩。

## 从检验转成模谱

对 $u\ge2$，用[相对熵二次式](../action/information.md#相对熵二次式)交换两份态的次序，
$$
     Q_u(g,f)=
       \sup_X [2\operatorname{Re}g(X)-g(XX^*)-u f(X^*X)] .
$$
只考虑中括号非负的 $X$，由 Cauchy 有
$g(XX^*)\le4$ 及 $f(X^*X)\le4/u$。置 $e=\mathbf1_{\{|X|>1\}}$，则 $f(e)\le4/u$，而 $Z=X(1-e)$ 为收缩，也有 $f(Z^*Z)\le4/u$。因此
$$
     |g(X)|\le\sqrt{g(Z^*Z)}+2\sqrt{g(e)}
                  \le C\exp(-c(\log u)^\beta).
$$
以 $u=e^T$，因为 $Q_u(g,f)$ 是 $(1+u\Delta_{f,g})^{-1}$ 在 $\xi_g$ 的均值，该谱函数在 (2) 所取区间至少为 $1/2$。这证明 (2)。反侧尾按 $\langle\xi_g,\Delta_{f,g}\xi_g\rangle\le1$ 有一次指数上界。特别
$$
         \int e^{c|\log x|^\beta}\,d\langle\xi_g,
                       \mathbf1_{\Delta_{f,g}\in dx}\xi_g\rangle
                                                       \le C         \tag{4}
$$
对充分小 $c>0$ 成立。输出有限矩阵后相对谱与 (2) 同样读取在支撑内。

若实际两态换为 $\tilde f,\tilde g$，满足 $\tilde f\ge c_1 f,\ \tilde g\le C_1 g$，则 (1) 立刻传递，因而 (2)、(4) 也传递。特别可将[同一枚补片选择](../membrane/effect.md#同一枚补片选择)作为真实联合态，另一态取其两边缘之积，保持所有上界。
