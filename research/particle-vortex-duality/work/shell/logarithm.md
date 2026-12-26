# 选普通桥的每一步只付对数

**有限图推导，待复核。** 在[按方差选路](erase.md)中，当普通直配稀少时，逐步使用角曲率的平均损失过贵。改用固定角压强的指数矩，直到停下才返回角曲率。结果把原格母步上能压低的方差幂从 $\delta^2/(1+\delta)$ 推到任意小于 $\delta$ 的数，$\delta=1-2\theta>0$。不需要在强场中推断普通端到场的机率。

## 总对数代价

保持[两端压强](cost.md#按指定弱端或普通直配抽路的指数代价)的 $H(t),d(t),T,D$，$t=1-\cos\theta'$。每一步可以从当前图、已有步列及绝对时间中选普通端权 $f,g\ge0$，按 $K_h(f,g)>0$ 归一抽真实直配。只计入当前的
$$
            b(f,g)=\log\left(1+
                       \frac{\langle z_f z_g\rangle_h}{2K_h(f,g)}
                            \right).
$$
按[普通直配 (2)](cost.md#给普通直配)对两端积分，给定已读资料，这一步的 $\mathbb E e^{d(t)}\le e^{b(f,g)}$ 对 $0\le t\le1$ 同时成立。因而当累计代价至多确定数 $B$，对最终余图有
$$
        \mathbb E e^{d(t)}\le e^B \quad(0\le t\le1),\qquad
        \Pr\{D\ge a\}\le C\exp\left(B-
                    \frac{c a}{\log^2(2+T/a)}\right)
                        \quad(0<a\le T).                              \tag{1}
$$
第二式只用[零点截断与一次插值](cost.md#角曲率的尾部)的最后一步。也可允许随机终止并在超支以前停下。特别 $B=o(T)$ 就有 $T^p/T\to1$ 依概率成立，对 $B$ 与 $T$ 的比不需另付 $\log T$。若只关心固定比例的曲率下界，取 $t=1/2$ 及 $H(1/2)\ge T/2,\ H^p(1/2)\le T^p$ 已经足够。

## 同时压低多个方差

取[方差选择的有限图输入](erase.md#一份有限图估计)，测试数 $m$，原始纵向均值至多 $W$，严格矩指数 $\theta<1/2$。在 $0<\varepsilon\le1$ 下取
$$
     n=\lceil C_1 m\varepsilon^{-1/\delta}\rceil,\qquad
             B=n\log(1+W^2/(2\varepsilon)).
$$
至多做 $n$ 步即可，仍只在当前横向方差超过 $\varepsilon$ 的窗口中抽路。由 Ginibre，$m_{p,h}(f_i)\le W$，同号两腿至多 $W^2$，所以实际代价不超过 $B$。由[次数尾 (1)](erase.md#只按各窗的抽取次数求和)，$C_1$ 充分大时，得到同一份 $p$ 满足
$$
 \boxed{\quad
 \Pr\left\{\max_{1\le i\le m}K_h^p(f_i,f_i)>\varepsilon
                 \ \text{或}\ T^p<T-a\right\}
       \le e^{-n}+C\exp\left(B-\frac{c a}{\log^2(2+T/a)}\right).
 \quad}                                                             \tag{2}
$$

例如 $W\lesssim(1+T)^C$。令 $n_*=T/\log(2+T)$，$m=o(n_*)$。取任意 $\ell\to\infty$ 使 $m\ell=o(n_*)$，则 $\varepsilon=(m\ell/n_*)^\delta$ 可行，$B=O(T/\ell)$，$T^p/T\to1$ 依概率成立。这允许多达 $T^{1-\epsilon}$ 枚窗口，$\epsilon>0$ 任意固定。当 $W$ 有界，只须 $m=o(T)$，取 $n_*=T/\log(2+T/m)$ 即可。

## 正下密度母步上的量级

取[原格母步](mother.md#在非高斯母尺度上从体窗传到薄支撑)及标准柱，仍不假设磁极限。固定 $f$ 为整张中面的均匀概率，$a_R^2=X_R/R^3$。对 $f/a_R$ 应用 (2)，$W\lesssim(1+T)^\theta$。若沿子列 $T\to\infty$，对任意 $0<\lambda<\delta$ 可以只用 $O(T^{\lambda/\delta})$ 条中面普通桥，以趋于一的概率同时有
$$
   T^p/T\to1,\qquad
   \sup_{|b|\le f} K^p_h(b,b)\le a_R^2 T^{-\lambda} .
$$
若只要 $T^p\ge T/2$，在 $C_2$ 固定充分大时可以取
$$
 \boxed{\qquad
    \varepsilon=C_2\left(\frac{\log(2+T)}{T}\right)^\delta ,
        \qquad n=O(T/\log(2+T)).
 \qquad}                                                            \tag{3}
$$
确实此时 $\log(1+W^2/(2\varepsilon))=O(\log(2+T))$，而 $n$ 的主项有系数 $C_1 C_2^{-1/\delta}$，故 (2) 的第二项仍可指数下降。上述 $b$ 允许看到最后的 $p$ 才选，因为核逐项非负。

若另有临界非零全格距磁极限，对[磁化半径上的多窗 (5)](erase.md#磁化半径上的多窗)可将其中的 $\gamma$ 提高到任意小于 $\delta$ 的正数。故[整面一次逆矩](unmarked.md#包含侧壁的整张中面)若在子列上发散，能用上述抽路同时使整面覆盖窗的撤场复二点及带场磁化平方都有同一严格幂降，原柱曲率仍保留趋于一的比例。这里的幂降相对于 $T(s/R)^2$，保留了格距误差，未由此排除逆矩的发散。
