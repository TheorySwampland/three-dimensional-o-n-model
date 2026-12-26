# 两枚端点的随机矩阵测度与接触

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。采用[宽二荷纪录的单位](../tensor/apply.md#结论)，设 W，沿 $3/2<\rho<2$ 的纪录取共同子列，普通核 $G(e_1)=1$。置 $z=s^1+\mathrm i s^2$，$g_R=\langle z_0\bar z_{Re_1}\rangle$，$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$。下文关于对角接触的结论再要求可积二荷纪录。

取非负光滑紧支体窗 $h$，归一到 $G(h,h)=1$。对实连续函数写
$$
      C(p,q)=G(hp,hq),\qquad
      C(x,y)=h(x)G(x-y)h(y),\qquad
      m(x)=\int C(x,y)\,dy .
$$
在 $S=\operatorname{supp}h$ 上考虑总质量为二阶单位阵的随机正半定 Hermite 矩阵测度 $M$，四元数即可。记
$$
        M=\begin{pmatrix}a+t&u\\\bar u&a-t\end{pmatrix},
        \quad b=(t,u),\qquad
        D(p,q)=a(p)a(q)-b(p)\cdot b(q).
$$
这里 $a$ 为概率测度，$b$ 是五维实向量测度，$|b|\le a$，$b(S)=0$。故 $D$ 是对称概率测度，边缘为 $a$。同一实窗取两次给 $D(p,p)=\det M(p)$，用实本征值之积。

## 从有限图到两条独立的连线

令 $h_i^R=R^{-3}h(i/R)/\sqrt{g_R}$，$p_i=p(i/R)$，写 $Z_R(p)=\sum h_i^R p_i z_i$。在有限偶周期图上用[同号端点矩阵 (1)](../../../../phase-diagram/work/inequality/frame.md#结论)，取二阶、四元数，以带权总矩阵 $H=\sum h_i^R M_i$ 的 $\det(H)^2$ 重权归一，再将各矩阵换成
$$
           M_i^R=h_i^R H^{-1/2}M_i H^{-1/2}.
$$
$\det H=0$ 时去掉该样本，因为所有支在 $h>0$ 上的非负权矩阵共有其零方向，相关行列式都为零。半径与复腿的固定规范因子在分子分母同时消去。令 $M_R$ 在 $i/R$ 的值为 $M_i^R$，则对任意实表都有精确式
$$
 \mathbb E D_R(p,q) D_R(u,v)
    =\frac{\langle Z_R(p) Z_R(q)
                     \overline{Z_R(u) Z_R(v)}\rangle}
                  {\langle |Z_R(1)|^4\rangle}.                     \tag{1}
$$
直接极化即可，故格点上的任意位置权都可用。有限图还可选择取实、复数域时，$b$ 的维数随之改为二、三。

先在固定 $R$ 以矩阵测度的弱紧性取热力学子列，(1) 右端保留原温度的态。再令 $R\to\infty$ 取同样的子列，得 $M$。所有这样的极限都有
$$
  \boxed{\begin{aligned}
     \mathbb E D(dx,dy)&=m(x)m(y)\,dx\,dy,\\
     \mathbb E D(p,q)D(u,v)
        &=\tfrac12[C(p,u)C(q,v)+C(p,v)C(q,u)] .
     \end{aligned}}                                                 \tag{2}
$$
这只用 W 的四点式及分母趋二。先对光滑测试传递，再用一致逼近。从 $M$ 独立抽两份有序点对 $(x,y),(x',y')$，每份用 $D$。撤去 $M$，按 (2) 相当于先独立抽两条按 $C$ 的连线，再等概率交换第二列。单个样本的 $D$ 一般并非乘积。

记 $b=n a$，则 $\int n\,da=0$，$|n|\le1$。由 (2) 得
$$
 \begin{aligned}
  2\mathbb E [a(dx)a(dy)]&=[C(x,y)+m(x)m(y)]\,dx\,dy,\\
  2\mathbb E [b(dx)\cdot b(dy)]&=[C(x,y)-m(x)m(y)]\,dx\,dy .
 \end{aligned}                                                       \tag{3}
$$
特别 $a$ 几乎处处无原子。按 $a(dx)a(dy)$ 偏置后，给定两点，
$$
   \mathbb E[|n(x)-n(y)|^2+1-|n(x)|^2+1-|n(y)|^2\mid x,y]
      =\frac{4m(x)m(y)}{C(x,y)+m(x)m(y)}
      \lesssim_h \frac1{G(x-y)} .                                  \tag{4}
$$
因为 $G*h$ 在 $S$ 上有界。这里的偏置是 $a$ 的两个独立点，若直接用 $D$ 就已经按方向差另付了一次权。

还有一个逐样本推论。$a$ 的奇异部分几乎处处有 $|n|=1$。确实，
$$
 (1-|n(x)|^2)a(dx)a(dy)\le 2D(dx,dy).
$$
对 $|x-y|\le r$ 积分后除以 $r^3$，由 (2) 期望有界。Lebesgue 微分定理给出 $r^{-3}a(B_r(x))$ 在 $a$ 的奇异部分几乎处处趋无穷，Fatou 即给所述推论。该论证不要求 $a$ 是纯奇异测度。

## 把格点行列式放回原样本

再要求同一列满足[可积二荷纪录](../frequency/residual.md#等式)，即也有指数小于 $3/2$ 的纪录。令 $\alpha=1/\sqrt2$。取非负光滑紧支近似单位 $\varphi_\epsilon$，写 $p_{\epsilon,x}(y)=\varphi_\epsilon(x-y)$。对连续实窗 $v$，定义
$$
 \begin{aligned}
     L_R(v)&=\frac{R^3g_R}{\alpha b_R}
                         \sum_i v(i/R)\det M_i^R,\\
     L_\epsilon(M;v)&=\int v(x)\det M(p_{\epsilon,x})\,dx .
 \end{aligned}
$$
可将 $v$ 连续延拓至 $S$ 邻域。则
$$
  \boxed{\quad
      \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
         \mathbb E |L_R(v)-L_\epsilon(M_R;v)|^2=0 .
        \quad}                                                       \tag{5}
$$
从而 $L_\epsilon(M;v)$ 有二阶极限 $L(v)$，可同时取为 $M$ 可测的非负有限测度 $L$ 的积分。在上述子列上 $(M_R,L_R)$ 依律收敛到 $(M,L)$，各固定连续测试的二阶矩也收敛。它的矩为
$$
 \begin{aligned}
      \mathbb E L(dx)&=m(x)^2\,dx,\\
      \mathbb E L(dx)L(dy)&=C(x,y)^2\,dx\,dy,\\
      \mathbb E L(dx)D(p,q)&=C(x,p)C(x,q)\,dx ,
 \end{aligned}                                                       \tag{6}
$$
其中 $C(x,p)=\int C(x,y)p(y)\,dy$。特别，$L$ 以正概率非零，几乎必然无原子。$L$ 支在 $\operatorname{supp} a$ 内，因为远离此支撑的紧集在所有充分小 $\epsilon$ 时都没有质量。

证明 (5)。在 (1) 中把每种两点权换成对应磁乘积，就把随机矩阵测度上的二次距离等距送到原图磁读数的二次距离，后者须除以 $\langle|Z_R(1)|^4\rangle$。对角项 $L_R(v)$ 对应的恰为
$$
         \frac{1}{\alpha R^3 b_R}\sum_i h(i/R)^2 v(i/R)z_i^2 .
$$
先取 $v$ 光滑。由[余张量消失 (1)](../blocktilt/vanish.md#全部有限分量在可积二荷纪录上没有余张量)，该项的极限是 $:P^2:(h^2v)$，$P$ 为核 $G$ 的标准复高斯场，$\mathbb E P(f)\overline{P(g)}=G(f,g)$。平滑项对应的是 $\int v(x)Z_R(p_{\epsilon,x})^2\,dx$。固定 $\epsilon$，可以先用有限 Riemann 和，再传所有二次距离。误差一致性也可直接在 (1) 左边使用 $D_R$ 的概率测度性质。在极限高斯律中，$G^2$ 局部可积，由二阶平移连续性和 Wick 缩并有
$$
              \int v(x)P(hp_{\epsilon,x})^2\,dx
                      \longrightarrow {:P^2:}(h^2v)
                                    \quad\text{于二阶范数}.
$$
于是得 (5)。同样把两种平滑尺度相比得到极限 $M$ 上的二阶 Cauchy 性。连续窗由非负性及稍大光滑窗的二阶界传递；在可数稠密族和总质量上取几乎处处收敛的同一子列给出正测度。先对固定平滑式用矩阵测度的弱收敛，再用 (5) 即得联合收敛。(6) 由 (2) 平滑取限。全程没有把弱收敛直接用于格点上恰好相等的两处。

## 可分解的极限尚未排除

只靠 (2)、(5) 的极限公式及 (6) 还存在下述可能。取[一阶矩阵](../../../../phase-diagram/work/inequality/frame.md#结论)同时以 $h$ 归一，在格距极限取得概率测度 $\ell$，则 $\mathbb E\ell=m\,dx$，$\mathbb E\ell(dx)\ell(dy)=C(x,y)\,dx\,dy$。取两份独立的 $\ell,\ell'$，让 $M=\operatorname{diag}(\ell,\ell')$，再用一个共同随机酉阵旋转。直接展开可得 (2)。在此例中 $L$ 是两份独立测度的交叠，即各自平滑后逐点相乘的二阶极限。此例未实现格点的压缩律或真桥的空间限制。要由 (5) 得到矛盾，需要另用格点信息。
