# 一枚固定真二荷作两臂前缀的远端

**研究推导，待复核。** 在[近端记录混合](barycenter.md)中固定 $y$，$|y-x|\asymp R$。把母测度及单位换为
$$
       d\mu_y=C^p(Z-2y)\,d\alpha,\qquad
                m=K(x-y)\asymp M_R=b_R^2 .
$$
全部其它记号不变。对这些量仍有[混合估计 (1)](barycenter.md)，其中误差改为
$$
     \boxed{\quad
      \mathcal D=\sum_s\lambda_s^2(H_s/w_s)^2+
                  \sum_s\lambda_s\left[\frac{s}R+
                                 \frac{b_s}{b_R}(h/R)^{1/4}\right].
          \quad}                                                    \tag{1}
$$
特别地所需的真终点可以是任一位置，不必平均方向。

## 根闭迹命中小盒

未归一普通根闭迹 $\mu_{yy}$ 的总质量为一。对 $S=x+Q_h$，有
$$
       \mu_{yy}\{\gamma\cap S\ne\varnothing\}
               \lesssim b_R\sqrt{h/R}.                            \tag{2}
$$
先条件于 $S$ 内全部真实自旋。按[混合触面界 (1)](../../embedding/association/probe-mirror.md#混合界)在使用镜像以前的证明，单点时所求质量至多
$$
                    E\, |E(z_y^2\mid s_S)| .
$$
确实固定 $S$ 后把 $m=E(z_y\mid s_S)$ 和 $U$ 为指定配对避开 $S$ 的条件读数代入同一不等式，有 $1-U\le |m|^2-|E(z_y^2\mid s_S)-m^2|\le |E(z_y^2\mid s_S)|$，条件集不必是平面。有限盒穷竭时条件读数用同一[边缘密度传递](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)。对任意中心化的 $S$ 上复读数 $F$，$E|F|^2=1$，取分开 $S,y$ 的中间坐标镜面 $\vartheta$，由反射 Cauchy 和[块最大相关 (1)](../../continuity/maximal.md)
$$
            |E[\bar F z_y^2]|^2
                        \le K(y-\vartheta y) E[\bar F\,\vartheta F]
                        \lesssim b_R^2 h/R .
$$
这里 $h/R$ 充分小，$K$ 用 $R$ 处的固定倍率比较。对 $F$ 取上确界得到 (2)。

在 $\pi_s$ 的支撑上，原点到 $y$ 的距离换为 $z$ 到 $y$ 时，
$$
                  K(z-y)=K(x-y)+O(b_R^2 s/R).
$$
由[联合谱锥 (1)](../../ward/flux/cone.md)取达到最大位移的坐标为时间，单点换成 $z^2$。半径 $cR$ 的复盘内二点插值上界是轴上 $K(\lfloor c R\rfloor e_1)\lesssim b_R^2$，Cauchy 给出该式。

令 $V$ 为 $\pi_s$ 的支撑。由[普通根闭迹 (3)](shade.md#接成一条普通根闭迹)的同一切口，有
$$
                  \int T_V^2\,d\mu_{yy}\lesssim b_R (s^3 b_s)^2 .
$$
这里 $V$ 离根 $\asymp R$，用 $s$ 的二荷纪录给其它位置分格，$x$ 处原根的 $b_s$ 换为 $y$ 处的 $b_R$。具体地对 $n$ 个互距 $\ge l$ 的标记，$n$ 为充分大奇数，费用为 $C_n b_R [b_s(s/l)^\rho]^n$。底层及插值用 $\mu_{yy}\{T_V>0\}\lesssim b_R$，由六面反射。像[小孔的平均损失 (2)](barycenter.md#一处小孔的平均损失)一样，在 $z$ 处切开根闭迹，故
$$
 \begin{aligned}
  \operatorname{av}_{z}\sup_p [K(z-y)-C^p(2z-2y)]
       &\lesssim s^{-3}\int T_V\mathbf1_{\{\gamma\cap S\ne\varnothing\}}
                                                    \,d\mu_{yy}\\
       &\lesssim b_R b_s(h/R)^{1/4}.
 \end{aligned}
$$
这就是 (1) 中的最后一项。

## 保留外端的额外二荷因子

说明[同壳计算 (1)](meridian.md)和[异壳计算 (4)](barycenter.md#不同壳的真中介)可同时使用新 $M_R$。取 $Q=2y$。对于 $|z-x|,|w-x|\lesssim t$，$t\ll R$ 也是联合纪录，同一单段及接链给
$$
       F(Q,2z)\lesssim b_R^2,\qquad
       F(Q,z+w)\lesssim b_R^2\Theta_t,
$$
其中 $F(P,T)=C(P-T)$。两点相距在 $[l,2l)$ 时，若 $l\ll t$，还可把 $\Theta_t$ 换为 $(l/k)\Theta_k$，$k=k(l)$ 是真二荷纪录。这里单段保留了两端同点费用 $K$，分段以同一个 $y$ 为锚。于是同壳计算中 (2) 的粗界分组和交换表及 (3) 中的双换端，凡 $Q$ 两腿还在同一份输出里，全部以新的 $M_R$ 计。$Q$ 已拆开的输出各带一枚 $y$，它们仍以原来的 $a_R$ 计。小值集的分母也是 $F(x+y,z+w)$，故 (4) 和最终的范数逐项成立。

异壳计算中 $J_1,J_3$ 的上界按上面两式直接改用新 $M_R$，$B,J_2,J_4$ 不变。最后积 $d\alpha$ 的 Gram 展开中，前缀恢复与新小孔估计均已具备，沿用原来的加权求和即得 (1)。

同一根闭迹估计也给放宽后的
$$
       \|\mu_y/m-\nu\|_{\mathrm{TV}}
                              \lesssim\sqrt{\mathcal D}.
$$
对 $\mathcal D\ge1$ 用概率质量即可。$y$ 可再作任意正混合，逐份的归一化不可少。
