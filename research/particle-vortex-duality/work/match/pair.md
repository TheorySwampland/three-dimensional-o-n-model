# 从一个方差到分离二点的高质量谱

**研究推导，待复核。** 考虑[全尺度匹配](scale.md#比较的两个极限)所用的 XY 列，$R=a^{-1}\to\infty$，$0<\beta_R\le\beta_\chi$。在某个正的磁单位 $z_R$ 下，$R^{-3}z_R\sum_x s_x f(x/R)$ 在紧盒上二阶矩有界，且一对正距分离的非负同色磁窗协方差有正下极限。均取全格自由态。用[单键和线积分](../current/start.md)的单位，添一项假设

$$
 \boxed{\quad
 \sup_R \mathbb E_0 I_R(h)^2<\infty
 \quad\text{对某一个实光滑紧支 } h,\quad
 \operatorname{curl} h\ne0,\qquad I_R(h)=(n,A(h)).
 \quad}                                                            \tag{1}
$$

只须**当前温度**、同一列上的有界性。该假设可由[双向复返](../bound/selection.md)或[周期尺度选择](../current/density.md)的条件产生，在[已知非高斯列](../current/start.md#一条可直接使用的临界列)上尚无无条件证明。下文不要求跨尺度的流方差上界。

## 结论

沿任意再取列还可抽出带接触项的完整二点极限，[调温两点 (2)](../bound/heating.md#结论)的公式成立。记其横向乘子为

$$
 F(u)=a_\infty u^2+\int_{[0,\infty)}\frac{u^2}{u^2+M^2}\,d\rho(M),
 \qquad a_\infty\ge0,\qquad \int\frac{d\rho(M)}{1+M^2}<\infty .
$$

有模型常数 $\tau,\delta>0$，对每个这样的极限有

$$
 \boxed{\quad
  \liminf_{n\to\infty}\frac1n
   \#\{1\le j\le n:\ \rho([0,2^j])\ge \tau 2^j\}\ \ge\ \delta .
 \quad}                                                           \tag{2}
$$

特别地，**去掉任意二次接触项后，仍有无穷总谱重**。两种轴向分离二点在所有距离严格有号，在正下密度的二进短距离上同时至少为常数乘距离的负四次幂。这里没有断言光滑的质量密度、每个质量环带都有质量，或 $a_\infty=0$。

若只要求 XY 与规范侧的**分离二点**在每组不交紧支光滑窗各自有相同的极限，XY 用 $I_R$（即实角流的负二点），则在[规范侧长度换算](scale.md#比较的两个极限)下，仍须

$$
                   e_l^2 L_l\to\infty,\qquad
                   \sup_l M_l L_l<\infty,                          \tag{3}
$$

其中第二项只需各坐标方向的线性反射谱隙下界 $M_l$。第一项只用规范侧的方差界，不用规范侧的全正交协变。两侧都允许任意另加的局部接触处方。这里 (1) 必须在 XY 的**原始**响应上检查。

## 一个窗读出尺度

用[谱记号](../bound/selection.md#判据)
$$
 b_R(s)=\widehat K_{00,\beta_R}(0,1/s,0)+2-2\cos(1/s),\qquad Y_R=R b_R(R).
$$
(1) 等价于 $\sup_R Y_R<\infty$。由[逐温度乘子及平滑估计](../bound/heating.md#二次型比较给逐温度的紧性)，在 $|p_i|\le\pi R$ 及 $l\ge1$ 上有
$$
 R\|\widehat K_{\beta_R}(p/R)\|\le C Y_R(1+|p|^2),\qquad
 U_R(l)\le C l^{-3} b_R(l),\qquad
 b_R(l)\le C(1+R^2/l^2)b_R(R),
$$
$U_R(l)=\langle j_1(0)j_1(le_0)\rangle_{\beta_R}$。此处全频比较与反射归纳均直接用实际逆温的 [Stieltjes 表示及转移界](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)，常数的温度一致性见[实际逆温的相位估计](../bound/heating.md#一对分离磁窗迫使热流保留高质量谱)。正向取线积分窗的 Parseval 公式即可。

反向设沿再取列 $Y_R\to\infty$。给全部读数除以 $Y_R$，附加项 $R(2-2\cos(1/R))/Y_R\to0$。由上述三界，照[归一谱的紧性和转角](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#为何接触二次项不改变转角)可再取极限，归一乘子为 $f(|p|)\Pi(p)$，$\Pi(p)=I-pp^{\mathsf T}/|p|^2$。其中 $f$ 有与 $F$ 相同的正测度表示，且 $f(1)=1$。该证明用的固定临界点相位下界只为消去附加项，此处已直接满足。每一质量核在 $u$ 与 1 的比值至少为 $\min(1,u^2)$，故
$$
 \lim_R Y_R^{-1}\mathbb E_0 I_R(h)^2
     =\int f(|p|)\,|\Pi(p)\widehat h(p)|^2\,\frac{dp}{(2\pi)^3}>0 .
$$
非零旋度正好保证严格号，矛盾。于是 $Y_R$ 有界。现在不作归一，在[同一证明](../bound/heating.md#二次型比较给逐温度的紧性)中把临界上盖改为上述三界，就得所称的完整二点极限和离零局部一致收敛。

## 单键估计传入极限

记 $g_R(l)=G_{\beta_R}(le_0)$。按[分离磁见证的换算](../current/rectangle.md#只用一次分离磁协方差选取短尺度)，在某个固定 $d>0$ 处 $z_R^2g_R(\lfloor dR\rfloor)$ 下极限为正，且
$$
                 z_R^2g_R(l)\le C(R/l)^3,\qquad 1\le l\le R .
$$
轴向单调和对数凸性把正下界传到每个固定倍半径。将对数线性插值，在正半轴上用凸函数的局部紧性再抽列，得局部一致极限 $G(t)=\lim_R z_R^2g_R(\lfloor Rt\rfloor)>0$。令
$$
 \begin{aligned}
 N(t)&=\lim_R -R^4\langle j_0(0)j_0(\lfloor Rt\rfloor e_0)\rangle
        =\frac1{2\pi t^3}\int(1+tM)e^{-tM}\,d\rho(M),\\
 U(t)&=\lim_R R^4 U_R(\lfloor Rt\rfloor)
        =\frac1{4\pi t^3}\int(1+tM+t^2M^2)e^{-tM}\,d\rho(M).
 \end{aligned}                                                     \tag{4}
$$
这是[质量分解 (3)](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#归一的角流测度)的轴值。对固定 $0<t\le1$，把[单键下界 (1)](../bound/strip.md)用于 $\lfloor tR\rfloor$，得
$$
 \begin{aligned}
 t^4\min(N(t),U(t)) &\ge c\exp[-C(D(t)+J(t))],\\
 D(t)&=\int_0^1\log\frac{G(tu)}{G(t)}\,du,\qquad
 J(t)=\int_0^1\log(1+(tu)^4 U(tu))\,du .
 \end{aligned}                                                     \tag{5}
$$
确实，内半径取 $l=\lceil u\lfloor tR\rfloor\rceil$，有 $l^4 U_R(l)\le C R/l$。两个对数都以 $C_t+C\log(1/u)$ 支配，故能逐项取极限。这里的积分只剩有限质量谱，纵使存在二次接触项也如此。

## 短距离的计数

置 $t_j=2^{-j},\ s_j=t_j\rho([0,1/t_j])$。由测度界
$$
                   s_{j+1}\ge s_j/2,\qquad s_j\le C_\rho 2^j .
$$
另一方面有模型常数 $C_0$ 使
$$
                \limsup_{n\to\infty} n^{-1}\sum_{j=1}^n D(t_j)
                    \le C_0 .                                      \tag{6}
$$
事实上 $D(t_j)\le\sum_{k\ge1}2^{-k}\log(G(t_{j+k})/G(t_j))$。对 $1\le j\le n$ 的和望远镜相消后，至多为 $\sum_k2^{-k} k\log(G(t_{n+k})/G(t_1))$，再用 $G(t)\le C t^{-3}$ 即得。单位选择只改变有界余项。

固定 $0<\tau\le1$。在 $1,\ldots,n$ 中标记所有 $s_i\ge\tau$ 的项。每段相连的标记向前再盖住同样多的下标，合计覆盖数至多是标记数的两倍。若标记数少于 $n/64$，由 (6)，对所有充分大的这种 $n$ 都可在 $[n/8,n/4]$ 中找一枚未覆盖的 $j$，使 $D(t_j)\le C_1$，$C_1$ 是固定模型常数。

对这枚 $j$ 及所有整数 $k\ge0$ 有
$$
                           s_{j+k}\le\tau 2^{2k}.                   \tag{7}
$$
在未标记的范围这是定义。在一段右端小于 $n$ 的标记内，由首个右邻未标记项反推至多付 $2^\ell$，$\ell$ 为段长。因 $j$ 在扩展以外，有 $k\ge\ell$。若段触及 $n$，或下标超出 $n$，则 $k\ge(n-j)/2$，故 $k-j\ge n/8$，用 $C_\rho 2^{j+k}$ 即可。最后这步只要求 $n$ 充分大，可依赖 $\rho,\tau$。

令 $t=t_j$。在 (4) 中先读 $M\le1/t$，再读 $2^{k-1}<tM\le2^k$。由 (7)，各段质量至多为 $\tau 2^{3k}/t$。故对 $0<u\le1$，
$$
 (tu)^4\max(N(tu),U(tu))
          \le C\tau u\left(1+\sum_{k\ge1}2^{3k}e^{-u2^k/4}\right)
          \le C'\tau u^{-2}.
$$
于是 $J(t)\le C_2$，同时 $t^4 N(t)\le C'\tau$，与 (5) 矛盾，只需预先按 $c,C,C_1,C_2,C'$ 取充分小的 $\tau$。这证明 (2)，可取 $\delta=1/64$。被标记的每个 $j$ 在 (4) 保留 $M\le2^j$ 即得分离二点的下界。

## 从分离二点限制长度

若沿规范侧一条子列 $b_l=e_l^2 L_l/(4\pi^2)$ 有界，按[全阶界的二阶部分](../gauge/source.md#极限和全阶界)再取弱算子极限，得有界平移不变协方差，其乘子记为 $\Sigma$。分离配对相等蕴含 $F\Pi-\Sigma$ 的逆 Fourier 变换支在原点，故差为次数至多二的矩阵多项式。因
$$
                 \lim_{u\to\infty} F(u)/u^2=a_\infty ,
$$
二次齐次部分只能是 $a_\infty |p|^2\Pi(p)$。可将动量缩放后除以缩放倍数的平方，在离零紧环带用分布收敛读出。减去它后，一次项亦为零，由两边动量反演对称性即得。于是 $F(u)-a_\infty u^2$ 有界，单调收敛给 $\rho([0,\infty))<\infty$，违反 (2)。这也说明任意局部处方不能改变结论。

对第二项，取非负小窗只测法向分量，沿其法向反射，窗和像距离正。由 (4) 及连续性，支撑足够小的此类镜像二点有严格正极限。将镜面朝窗平移固定小距离 $d>0$，两窗仍分离，故新二点有界。在规范侧，原反射平方至多是新平方乘 $\exp(-2d M_l L_l)$，用[移动镜面的论证](scale.md#只用互离四点限制质量)即可。故 $M_l L_l$ 有界。结合第一项，仍须 $e_l^2/M_l\to\infty$。

只从分离二点的收敛尚未推出 (1)。在没有 (1) 时，(5) 中的格点对数平均可能在 $l/R\to0$ 处集中。[互离四点](scale.md)和[中心化字符](noise.md)有各自绕开这一条件的方法。
