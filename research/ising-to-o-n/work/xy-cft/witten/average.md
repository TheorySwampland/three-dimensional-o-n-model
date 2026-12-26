# 在四个高斯坐标上取球平均

**有限维定理，研究推导待复核。** 仍取 $Y=X+Z$，$|X_i|\le a\le1$，标准高斯 $Z$ 独立，$\mu=p\,dy$，$F$ 为从 $\mu$ 到标准高斯 $\gamma$ 的凸梯度，$G=F^{-1}$。固定四元集 $I$ 和 $K=I^c$。$\iota_I$ 将四维向量放到 $I$ 中。取 $\theta$ 在四维单位球中均匀，$0<h\le a$。对 $z\in\mathbb R^n$ 置
$$
          Y_\theta(z)=G(z+h\iota_I\theta),\qquad
                    G_h(z)=E_\theta Y_\theta(z).
$$
$G_h$ 是光滑的凸梯度，导数大于等于单位阵，因此是全局微分同胚。对[改动四个实际报告](four.md)所得的 $Y^\circ$，可以用同一个 $G_h$ 作近似。关键是只付 $h^{-4}$，无需从[局部凸包](hull.md)的五个点分别付费。

## 先按实际值定位平均的中心

令 $w=F_K(Y)$，$x=Y_I+\xi$，其中 $\xi$ 独立均匀分布于 $[-3a,3a]^4$。解
$$
       z_h=(u_h,w),\qquad G_{h,I}(z_h)=x .
$$
解唯一，因为左边关于 $u_h$ 的导数大于等于单位阵。写 $\bar y=G_h(z_h)$，则
$$
              |F(\bar y)-z_h|^2\le4 a h+ h^2 .                       \tag{1}
$$
事实上收缩凸梯度满足
$|F(y)-F(y')|^2\le (F(y)-F(y'))\cdot(y-y')$，见[凸势两侧估计](hull.md#凸组合后的其余坐标)。用在 $Y_\theta(z_h),\bar y$ 并平均。右边只有
$$
       h E_\theta\,[\theta\cdot (Y_{\theta,I}(z_h)-u_h)] ,
$$
由[逐坐标位移](minor.md#逐坐标位移)至多 $2 a h+h^2$。左边至少是 (1) 左侧。因 $Y_I^\circ=\bar y_I=x$，由[固定四个实际值的位移 (3)](hull.md#固定四个实际值后的单调映射)得，对 $0<r\le1$，$L\ge10$，
$$
    \Pr\{|\bar y-Y^\circ|>r\}\le C e^{-c L^2}
                 +C(L/a)^4 n^{5/2}\sqrt{ah}/r^2.                    \tag{2}
$$
确实若 $s=3\sqrt{ah}\le1$ 可直接代入该式，余下情况用平凡界。$|x|_\infty>L$ 的尾用原报告的有界信号。

还可将随机中心换成标准高斯。对固定 $w$，$G_{h,I}(u,w)-u$ 是有界位移作四维球平均，故其导数范数至多 $C a/h$。这由平移球的对称差体积，或在球面分部积分得到。条件于 $w$ 的 $x$ 密度至多 $(6a)^{-4}$。在这个条件下换元，用 $h\le a$ 得 $u_h$ 的密度至多 $C h^{-4}$。而 $|u_h-x|_\infty\le a$，故对任意 Borel 集 $D$，
$$
   \boxed{\qquad
       \Pr\{z_h\in D\}\le C e^{-c L^2}
                       + C e^{C L^2} h^{-4}\gamma(D) .
     \qquad}                                                       \tag{3}
$$
只须在 $|u_h|_\infty\le L$ 上比较四维 Lebesgue 测度和四维高斯，$w$ 原已是标准高斯。因而若改值有固定负幂概率进入一个稀有集，取 $L$ 为 $\sqrt{\log M}$ 的适当倍数，$r=1$，则在全部充分小的 $h$ 上，用标准高斯作 $G_h$ 的输入，进入该集的一邻域的概率至少为 $h^4$ 乘固定负幂。这个幂不依赖于 $h$ 的下限。

## 平均前后的密度

定义自然对数的差
$$
             J_h(z)=E_\theta\log p(Y_\theta(z))-\log p(G_h(z)).
$$
对任意实数 $b$ 和任意 Borel 集 $E$，
$$
  \boxed{\qquad
     \gamma\{z:G_h(z)\in E,\ J_h(z)\le b\}
                       \le e^{b+h^2/2}\mu(E).
   \qquad}                                                         \tag{4}
$$
以 $\varphi$ 记标准高斯密度。因为正定矩阵上的对数行列式凹，而 $p(G)\det DG=\varphi$，有
$$
 \begin{aligned}
      \log[p(G_h(z))\det DG_h(z)]
        &\ge E_\theta \log\varphi(z+h\iota_I\theta)-J_h(z)\\
        &\ge \log\varphi(z)-h^2/2-J_h(z).
 \end{aligned}
$$
这里平均的位移为零。按 $G_h$ 换元即得 (4)。

## 真实后验均值的差

置
$$
 \psi(y)=\log E e^{y\cdot X-|X|^2/2},\qquad
 m(y)=\nabla\psi(y)=E[X\mid Y=y],\qquad s(y)=y-m(y).
$$
固定 $z$，设 $V=\operatorname{Var}_\theta Y_\theta(z)$。向量方差用中心化后的欧氏长度平方的均值。则
$$
 \boxed{\quad
  J_h(z)\le
      \tfrac12\left(\operatorname{Var}_\theta m(Y_\theta(z))
                       -\operatorname{Var}_\theta s(Y_\theta(z))\right)
  \le \sqrt{V\operatorname{Var}_\theta m(Y_\theta(z))}-V/2 .
 \quad}                                                            \tag{5}
$$
因为 $\psi=\log p-\log\varphi$ 凸，
$$
  J_h(z)+V/2
       =E_\theta[\psi(Y_\theta)-\psi(G_h)]
       \le E_\theta[m(Y_\theta)\cdot(Y_\theta-G_h)].
$$
展开平方再用 Cauchy 即得 (5)。特别地若 $J_h(z)>0$，后验均值在这只四维小球上的方差严格超过 $V/4$。这一项只在取平均之前的真实读数上计算，不需求平均点的后验。
