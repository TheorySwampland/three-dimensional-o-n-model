# 零质量支要求磁二点至少有二次幂附近的远尾

**条件定理，研究推导待复核。** 取[全列真实热律](law.md)的假设，$\mu=\mathfrak m(t)$，$G_t(r)$ 为点积磁二点，$t$ 在非负紧段。则任给 $\epsilon>0$ 和 $C<\infty$，
$$
             \boxed{\qquad
                  G_t(r)\ge c_{\epsilon,C} r^{-2-\epsilon}
                      \qquad(r\ge1,\ \mu r\le C).
                  \qquad}                                          \tag{1}
$$
这里不能直接取 $\epsilon=0$。相较于[原热磁下界](../mass/sharp.md)，以[定阶数的任意精度](push.md)代替了对固定磁包的有限幂估计。需要额外的全列磁共形、单盒恢复及临界低标量谱条件。**仍未排除质量函数恒零。**

## 用任意精度逼近远处的两流

[真实轴向流的下界](../thermal/rate.md#逐距离及谱权)给 $-U_t(j_0(0)j_0(2r e_0))\ge c r^{-4}$。在[磁包 (2)](push.md)取 $F=1$，两端间距大于一时，误差 $C_A h^A$ 可不依赖 $r$。确实 (3) 的起始匹配和纯磁差的空环估计都只在各端的**固定大小**壳内使用，两个预测盒分开后，删边代价只用本盒附近的曲率上盖。固定 $r$ 先送格距，$C_A$ 因而可共用。取 $0<\delta<\epsilon/(2-2\Delta)$，$h\asymp r^{-\delta}$，再取 $\delta A>4$。于是 $r$ 足够大时，
$$
           c r^{-4}\le
                |U_t(P^{[A]}_{h,0}(0) P^{[A]}_{h,0}(2r e_0))|
                       \le C_A h^{4\Delta-4} G_t(r)^2 .
$$
后一界用[两条跨组 Wick 边](../mass/tail.md#在远处读磁包的误差)。磁包均值为零、腿数为偶，至少两条跨组边各付 $G_t(r)$，其它边只用临界上盖。每腿自带 $h^\Delta$，包有 $h^{-2}$ 的外因子，得到所写幂。有限段的严格正下界用连续性和正谱。证得 (1)。

## 低质量谱和小纵场

写正的磁质量测度为
$$
         G_t(r)=\frac1{4\pi r}\int_0^\infty e^{-mr}\,d\sigma_t(m),
        \qquad \widehat G_t(k)=\int_0^\infty
                                   \frac{d\sigma_t(m)}{|k|^2+m^2}.
$$
这里用[真实磁场的正能量重构](../radial/purity.md#热磁场在原格质量尺度上可见)的标量谱表示，临界上盖和无磁接触保证三维位移核没有另加多项式。若 $\mu=0$，则任给 $\epsilon>0$，
$$
       \boxed{\qquad
          \sigma_t([0,s])\ge c_\epsilon s^{1+\epsilon},\qquad
              \widehat G_t(k)\ge c_\epsilon |k|^{-1+\epsilon}
                       \quad(0<s,|k|<1/2).
       \qquad}                                                      \tag{2}
$$
确实在 (1) 取 $\epsilon/3$，$r=C_1 s^{-1}\log(2/s)$。$m>s$ 的贡献不超过 $e^{-sr/2}\int e^{-mr/2}\,d\sigma_t(m)\le C e^{-sr/2}r^{1-2\Delta}$。$C_1$ 充分大时，可在 $m\le s$ 保留至少 $c r^{-1-\epsilon/3}$，吸收对数即得。放入 Fourier 正谱给第二项。

对齐次纵场的磁增压 $\Psi_t(H)$，若 $\mu=0$ 则还有
$$
                    \Psi_t(H)\ge c_\epsilon |H|^{3/2+\epsilon}
                                  \qquad(0<|H|\le1).
                                                                    \tag{3}
$$
在边长 $L$ 的盒中，单色磁总量方差由 (1) 至少为 $c_\delta L^{4-\delta}$。选整数 $L\asymp |H|^{-2/(4-\delta)}$，将磁指数只保留常数和二阶项，盒增压有正常数下界。用[单盒增压不超过体增压](../thermal/equation.md#留下间隙的平铺)，给出 $c_\delta |H|^{6/(4-\delta)}$，取足够小的 $\delta>0$ 即得。

因此对固定正剂量，要证明 $M>0$，可只证沿一列小场 $\Psi_t(H)=o(|H|^{3/2+\epsilon})$，任一 $0<\epsilon<1/2$ 均可；也可只在一列趋零非零动量证明 $\widehat G_t(k)=o(|k|^{-1+\epsilon})$，$0<\epsilon<1$。反向均由正质量下的有限磁化率及[实场 Wick 上界](../thermal/equation.md#从小场读出零频)。在位移空间，任意 $0\le\gamma<1$ 都有
$$
            M>0\quad\Longleftrightarrow\quad
                \int_{\mathbb R^3}(1+|x|)^{-\gamma}G_t(|x|)\,d^3x
                    <\infty\qquad(t>0).
$$
取 $\epsilon<1-\gamma$ 用 (1) 即可。此处各小量判据都留有严格的幂次余量。
