# 沿普通桥保留矩阵的先后次序

**研究稿，待复核。** 采用[磁链闭合](identity.md)的临界自由 XY、磁高斯子列及 $3/2<\rho<2$ 的二荷合格性。以下把分量变化带进[普通桥的时间矩](chain.md#实际时间的幂)，始终保留普通桥的原配对。先用两个无迹实对称矩阵，之后在[成对插入](scalar.md)中引入单位矩阵。

## 时空占据测度

取非负光滑紧支磁窗 $f,g$，使用[链 (7)](chain.md#实际时间的幂)的未归一化测度 $\Pi_{fg}$。固定有界开球 $E\subset\mathbb R^3$。在按 $R$ 放大的 $E$ 中，将每一步的实际停留时间除以 $R^3b(R)$。只在 $E$ 里按此速率计时，外面不计时。把时刻和当时位置（除以 $R$）记录为有限正测度 $\eta_R(dt,dx)$。即每段被保留的停留按顺序占一个时间区间，给这段区间的 Lebesgue 测度乘相应位置的点质量。令 $T_R$ 为总时间。时间边缘恰为 $\mathbf1_{[0,T_R]}dt$。这里固定半径后先取自由盒穷竭，允许在桥的测度上取聚点。

总质量在任意固定阶有界，见[幂界 (7) 的证明](chain.md#实际时间的幂)。因此对于 $\Pi_{fg}$ 下的随机有限测度及总时间，任一子列均能取弱收敛子列，记极限中的随机测度为 $\eta$、总时间为 $T$，对其积分的**有限测度**记为 $\mathbb M$，质量为 $\langle f,Gg\rangle$。确实 $\{T_R\le M\}$ 上只需紧集 $[0,M]\times\overline E$ 上质量有界的测度。极限的时间边缘仍为 $\mathbf1_{[0,T]}dt$，空间边缘记为 $\zeta(dx)$。纵使尚未赋予极限路径逐时的空间位置，测度的时间变量也可比较先后。

记
$$
             L(x)=(Gf)(x),\qquad R_*(x)=(Gg)(x).
$$
二者为有界连续函数。对 $l\ge1$，任意排列 $\pi$，用缩写
$$
       J_\pi(x_1,\ldots,x_l)=
          L(x_{\pi(1)})
          \prod_{i=1}^{l-1}G(x_{\pi(i)}-x_{\pi(i+1)})
          R_*(x_{\pi(l)}).
$$
无序空间矩为
$$
           \mathbb M\big[\zeta^{\otimes l}(dx)\big]
                              =\alpha^l\sum_\pi J_\pi(x)\,dx
                          \qquad(x\in E^l).                         \tag{1}
$$
这由[时间积分 (7)](chain.md#实际时间的幂)和[磁链 (2)](identity.md)极化得到。用连续近似从全空间窗过渡到 $E$，一阶密度 $\alpha L R_*$ 使边界邻域的误差趋零，高阶用一致矩和 Hölder。因此极限中边界没有质量。下文的 $\mathbb M[\cdot]$ 不再另除桥质量。

## 两种标记矩阵

取
$$
          B_1=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
          B_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
每个 $C_j$ 可独立为 $B_1,B_2$ 或其复线性组合。令 $\mathcal O(C_1,\ldots,C_l)$ 为按相应 $t_i$ 从小到大相乘的矩阵，同一时刻的歧义为零测。则对连续测试 $h$ 有矩阵等式
$$
 \boxed{\quad
       \mathbb M\int h(x)\,\mathcal O(C_1,\ldots,C_l)
               \prod_j d\eta(t_j,x_j)
        =\alpha^l\sum_\pi \int_{E^l}
                     h(x)J_\pi(x)\, C_{\pi(1)}\cdots C_{\pi(l)}\,dx .
        \quad}                                                       \tag{2}
$$
等式也确定矩阵值测度，故允许有界 Borel 测试。这里没有单独认定每个排列各自的系数就是对应实际次序的时间密度。

为证，先在每枚标记和两端的空间支撑都分离时使用[带符号切口 (2)](cumulant.md#带符号的格点恒等式)和其[单链极限 (4)](cumulant.md#先取两个分开盒内的窗口)。把 $X_1=\sqrt2\Re Z,\ X_2=\sqrt2\Im Z$ 分别放在首尾，$D_1=\Re U,D_2=\Im U$ 放在标记点。对一次指定次序的标记，按交替荷号规则求和，得到的矩阵正是相应 $B_i$ 的顺序积。可直接在普通复分量的两种起始符号 $\sigma=\pm1$ 上计算。每过一个标记，行走符号变成 $-\sigma$；$D_1$ 的切口权为一，$D_2$ 的切口权为 $\mathrm i\sigma$，因为标记荷号为 $-\sigma$。两端 $X_1,X_2$ 在首端的系数分别为 $1/\sqrt2,-\mathrm i\sigma/\sqrt2$，尾端按最终行走符号取共轭系数。换至这两行基便分别给 $B_1,B_2$。这验证左式在格点取极限时等于对应联合累积量。另一方面由[磁二次式](identity.md#磁读数的全部后果)及[链公式 (3)](chain.md#链公式)，每个经过次序给 $\alpha^l$ 乘同一个矩阵乘积，得到右式。

所有积分的绝对值由常数倍无序时钟乘积控制。按[撞点控制](chain.md#实际时间的幂)可去掉空间分离的限制。在时空测度的弱极限中，时间相等的集合由时间边缘无原子而为零测，故顺序积可以保留。用此法也可取端点相同的磁窗。由乘积测试逼近和有限测度唯一性得 (2)。

## 只要求谁在中间

置 $B_+=B_1+\mathrm i B_2,\ B_-=B_1-\mathrm i B_2$。因 $B_+^2=0$、$B_+ B_- B_+=4B_+$，在三个位置依次放 $B_+,B_-,B_+$ 得
$$
 \mathbb M\int \mathbf1_{\{s<u<t\ {\rm 或}\ t<u<s\}}\,
             d\eta(s,x)d\eta(u,y)d\eta(t,z)
  =\alpha^3
    \big[L(x)R_*(z)+L(z)R_*(x)\big]G(x-y)G(y-z)\,dx\,dy\,dz .          \tag{3}
$$
这条式子在 $x,z$ 接近而 $y$ 分离时没有 $G(x-z)$ 奇性。

## 空间边缘几乎处处奇异

由 (1) 的二阶，$\zeta$ 无原子。还有
$$
                           \zeta\perp dx
                         \qquad\mathbb M\text{ 几乎处处}.          \tag{4}
$$
为证明，取 $E$ 中直径 $d$ 的非空开集 $C$，边界零测。记 $G_C$ 为 $C$ 内的积分算子。由 (1) 的矩，对任意 $\lambda>0$ 有
$$
   \mathbb M[1-e^{-\lambda\zeta(C)}]
     =\alpha\lambda\langle L,
                     (I+\alpha\lambda G_C)^{-1}R_*\rangle_{L^2(C)}.    \tag{5}
$$
事实上在原点有指数矩，因为每个次序的积分至多是 $C_0 C_1^l$，用有界区域内 $G$ 的行和即可。先在小 $\lambda$ 比较级数，再在右半平面全纯延拓；$G_C$ 是有界正算子，所用正性见[逐质量的正核](../clock/laplace.md#一个紧自伴算子)。

令 $u=(I+\alpha\lambda G_C)^{-1}R_*$。在 (5) 中把 $f$ 改成 $C$ 内任意非负光滑测试。左边至多为总桥质量，故
$$
               0\le R_*-\alpha\lambda G_Cu=u
                                       \qquad\text{在 }C\text{ 内}.
$$
这里应用 (5) 到每个这类窗时，右边完全由 $G$ 确定，不要求共用一个路径极限。又 $G\ge G(d)\gtrsim1/d$ 在 $C-C$ 内成立，最后一步对小 $d$ 来自磁质量谱在某个有界质量档上有正质量。由 $u+\alpha\lambda G_Cu=R_*$ 得
$$
                   \alpha\lambda\int_C u\le C_g d .
$$
回到原窗的 (5)，送 $\lambda\to\infty$ 得 $\mathbb M\{\zeta(C)>0\}\le C_{f,g} d$。以边长 $2^{-n}$ 的开格与 $E$ 的交集覆盖，格面上时间几乎处处为零。被赋予正时间的格子总体积的期望为 $O(2^{-n})$，沿二进列趋零。每一级的这些格子之并均承载全部质量，取交得 (4)。

## 给定空间位置的时刻惟一

对 $\mathbb M$ 几乎每个样本，$\eta$ 关于 $\zeta$ 的条件时间测度在 $\zeta$ 几乎处处是点质量。用两个不交且有正间隙的有理开时间区间 $I,J$，只需证相应空间投影 $\zeta_I,\zeta_J$ 互奇异。取一个有理开区间 $I'$ 严格位于二者之间。取两个正距的小开盒 $C,D$，用 (3) 得
$$
  \sup_{\epsilon\downarrow0}
     \mathbb M\left[
      \zeta_{I'}(D)
      \iint_{C^2} h_\epsilon(x-z)\,d\zeta_I(x)d\zeta_J(z)\right]
                      <\infty ,                                   \tag{6}
$$
其中 $h_\epsilon=\chi_\epsilon*\chi_\epsilon$，$\chi_\epsilon$ 为实偶非负光滑紧支逼近单位。因 $y\in D$ 离 $x,z\in C$ 有正距，积分密度一致有界，故得此式。

取 $\epsilon$ 沿确定的可数列趋零，Fatou 给括号内下极限几乎处处有限。若 $\zeta_{I'}(D)>0$，取 $\nu$ 为 $\zeta_I,\zeta_J$ 在 $C$ 上的最大共同子测度。则 $\|\chi_\epsilon*\nu\|_2^2$ 沿某子列有界。由弱紧性，$\nu$ 有二次可积密度。由 (4) 知 $\nu=0$。可在全部有理盒对上同时使用。若较晚区间有质量，则 $\zeta_{I'}$ 的质量为区间长度，且无原子。故每一点都有一个含它的小盒 $C$，另有正距的 $D$ 满足 $\zeta_{I'}(D)>0$。于是处处可用刚才的结论。若较晚区间无质量，则自然互奇异。取可数时间区间对即证条件时间惟一。

具体使用时，在联合测度 $d\mathbb M(\omega)d\eta_\omega(t,x)$ 下有 $t=t(\omega,x)$ 几乎处处。可在随机测度的标准 Borel 空间上作条件分解，或对每个有理区间用 $\zeta_I$ 相对于 $\zeta$ 的密度恢复该时刻。
