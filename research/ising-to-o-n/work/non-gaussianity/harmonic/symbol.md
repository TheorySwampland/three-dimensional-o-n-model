# 磁谱密度与倒频率处的盒内和

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期热力学极限](../../continuity/sphere.md)，假设 $m_*=0$。写 $G(x)=\mathbb E z_0\bar z_x$，$z=s^1+\mathrm i s^2$，$X_l=\sum_{|x|_\infty\le l}G(x)$。以下不要求 W 或二荷纪录。

## 结论

以归一 Haar 测度 $dp$ 计，$G$ 的谱有密度，且几乎处处
$$
 \boxed{\qquad
             \widehat G(p)\asymp X_{l(p)},\qquad
    l(p)=\max(1,\lfloor |p|_\infty^{-1}\rfloor),\quad
    p\in(-\pi,\pi]^3\setminus\{0\}.
 \qquad}                                                             \tag{1}
$$
特别地对任意整数 $R\ge1$，
$$
     \widehat G(p)\gtrsim X_R(1+R|p|_\infty)^{-2}.                    \tag{2}
$$
同一证明适用于任一中心化单点实读数及其非负自相关，要求各轴转移谱锥和混合性成立。分别取平面磁荷的实部也可用于高荷。

## 横向动量限制一维比较的代价

用[整面、半整面和斜面反射正性](../../continuity/glue.md)及[联合谱锥 (1)](../../ward/flux/cone.md#联合谱的下界)。后者关于局部词的证明只用这些反射、平移不变及有界性，对这里的态相同。以任一坐标为时间，把自配对的正谱测度记作 $\nu(dE,dq)$，$q$ 为横向动量。
由混合性 $E=0$ 没有质量，而 $E\ge c|q|_\infty$。故 $G$ 的谱测度在 $(t,q)$ 坐标为
$$
        \frac{dt}{2\pi}\int
          \frac{1-e^{-2E}}{(1-e^{-E})^2+4e^{-E}\sin^2(t/2)}
                          \,\nu(dE,dq).
$$
这由法向第 $k$ 阶 Fourier 系数为 $e^{-|k|E}$ 即得，$E=\infty$ 的核取一。各坐标给定其余两坐标后有条件密度，这一性质对去掉任一坐标的边缘仍成立，因为再作一次条件平均即可。逐次分解就有三维密度。

固定几乎处处的 $q$，由同一正混合，几乎所有 $t,u$ 满足
$$
       \widehat G(u,q)\gtrsim \widehat G(t,q)
            \min\left(1,\frac{t^2+|q|_\infty^2}{u^2+|q|_\infty^2}\right).
$$
事实上当 $E\le1$ 时分母可比 $E^2+t^2$，大能量时核有统一双边界。依次换坐标，若 $|p'|_\infty\le|p|_\infty$，先保留 $p$ 中模最大的坐标，换掉其余两项，最后再缩小最大项。因此
$$
            \widehat G(p')\gtrsim\widehat G(p)
                    \qquad (|p'|_\infty\le |p|_\infty).             \tag{3}
$$
半径可比时双向可比。这里和下文均指几乎处处的点对，有限次换坐标的例外集用 Fubini 去掉。

## 一圈的谱质量

由[轴值和与盒内和 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)和[轴值的向外衰减 (6)](../../continuity/prediction.md#逐点的尺度比较)，
$$
            X_L\lesssim (L/l)^2 X_l\qquad (1\le l\le L).            \tag{4}
$$
确实 $l^3 G(le_1)\lesssim X_l$，外壳用 $G(x)\le G(|x|_\infty e_1)\lesssim (l/|x|_\infty)G(le_1)$ 求和。

记 $B_l=\{|p|_\infty\le1/l\}$。有
$$
                    \int_{B_l}\widehat G(p)\,dp\asymp l^{-3}X_l.
$$
上界用三个坐标的 $l^{-2}|\sum_{j=0}^{l-1}e^{\mathrm i j t}|^2$ 之积，在 $B_l$ 有正底，Fourier 系数至多 $l^{-3}$ 且支在盒内。下界用三个 $(1-l|t|)_+$ 之积，所有 Fourier 系数非负且在盒内至少 $c l^{-3}$，再用 $G\ge0$。由 (4) 取大固定整数 $D$，环 $B_l\setminus B_{Dl}$ 仍有同阶质量。对几乎所有 $p$ 取 $l=l(p)$，半径与此环中半径可比，按 (3) 与环平均比较即得 (1)。用 (4) 及 $X_l$ 不减给 (2)。

## 有限盒上的负阶范数

令 $K$ 是 $G(i-j)/\lambda$ 在任意有限盒的压缩，$\lambda\asymp X_R$。写 $n=R^3$，窗 $h$ 在盒外补零，$\psi$ 可在全格任取有限支撑延拓。由 (2)、Parseval 和 Cauchy，
$$
 \boxed{\quad
   \left|n^{-1}\sum_i h_i\overline{\psi_i}\right|^2
      \lesssim
       (n^{-1}h^*K h)\ n^{-1}\!\sum_i
           \left(|\psi_i|^2+R^2\sum_{j=1}^3
                              |\psi_{i+e_j}-\psi_i|^2\right).
     \quad}                                                         \tag{5}
$$
右侧的差分按延拓后的函数求和。无需把压缩矩阵的逆同全格逆的压缩等同。
