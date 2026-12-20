# 任意分量数的双窗四阶亏损和有限场转角曲率

取有限零场铁磁单位球面图，$2\le N<\infty$。取平面正交坐标 $X,Y$，两只非负实窗 $f,g$。令
$$
 A=X(f),\quad B=X(g),\quad B^\perp=Y(g),\quad
 q=\langle AB\rangle,\quad
 K=\langle(A+B)^2\rangle,\quad D=-\kappa_4(A+B).
$$
$X(f)=\sum_i f_i X_i$，其余同理。下文要求 $q>0$，不必假定窗口互不相交。用实际加场强度 $t$ 定义
$$
 F_t(\theta)=\left\langle e^{t(A+B\cos\theta+B^\perp\sin\theta)}\right\rangle,
 \qquad T(t)=-\left.\partial_\theta^2\log F_t(\theta)\right|_{\theta=0}
            = t^2\langle Y(f)Y(g)\rangle_{t(f+g)X}.
$$
末式对 $t>0$ 由平面整体旋转的 Ward 恒等式得到。在本文中 $T(t)$ 是在两个磁窗上加场的曲率，$t$ 随窗口变化。尚不将它替换成把两组点直接固定在单位方向时的曲率。

## 结论

设 $0<\theta\le\pi/4$，$c=\cos\theta$。则对所有 $t>0$，
$$
 \boxed{\quad
 2\log\frac{2}{1+c}\ T(t)
   \ \ge\ \log\frac{F_t(0)}{F_t(\theta)}
   \ \ge\ (1-c)q t^2-\frac{D t^4}{24}.
 \quad}                                                               \tag{1}
$$
特别地，取 $c=1/\sqrt2$，
$$
 \boxed{\begin{gathered}
   t_*^2=12(1-c)q/D,\qquad
   D\,T(t_*)\ge c_0 q^2,\qquad
   c_0=\frac{3(1-c)^2}{\log(2/(1+c))}>0 .
 \end{gathered}}                                                       \tag{2}
$$
$D>0$ 由[负四阶量控制磁化响应](reciprocal.md#总磁化)可知。这里只用 $A+B$ 的四阶量。与[全锁定双窗比较](../os/vector/angle.md#两组正源的混合压强)中通过点积或坐标相关不等式的办法不同，下文直接控制角度至多 $\pi/4$ 时的配分，没有使用全维度的异轴负关联。

## 相差至多四十五度时的压强

更一般地，对任意 $d_i\ge0$ 和同一长度至多 $\pi/4$ 的实区间内的角 $\varphi_i$，设
$$
 V=\sum_i d_i(X_i\cos\varphi_i+Y_i\sin\varphi_i).
$$
则在所有实 $t$ 上
$$
                  \log\langle e^{tV}\rangle
                            \le \tfrac12 t^2\langle V^2\rangle .         \tag{3}
$$
该式也适用于[高斯降维图 (3)](localization.md#球面图的应用)中平面场为零的情形，平面外允许实场、负半定二次单点项和该处的各向异性耦合。

先在降维后的三分量图或圆周图上证明。取[稳定逼近](localization.md#稳定性适用范围)，在两种荷变量中代入 $p_i=t d_i e^{-\mathrm i\varphi_i},q_i=t d_i e^{\mathrm i\varphi_i}$。平面整体转动允许将角区间中心置零。每一近似的常数项归一为一，荷数平衡使其为 $t^2$ 的多项式，荷交换对称使其系数为实。若 $|\arg t|<3\pi/8$，所有非零的 $p_i,q_i$ 实部严格为正，故不为零。零权先在多项式层面用严格正权逼近，Hurwitz 和非零常数项排除问题。因此在 $x=t^2$ 平面，各根都与负实轴夹角至多 $\pi/4$。

将多项式分解为 $\prod_j(1+\lambda_j x)$，有 $|\arg\lambda_j|\le\pi/4$。对实 $x\ge0$，
$$
    |1+\lambda_j x|^2
      =1+2x\Re\lambda_j+x^2|\lambda_j|^2
      \le1+2x\Re\lambda_j+2x^2(\Re\lambda_j)^2
      \le e^{2x\Re\lambda_j}.
$$
相乘取极限，$\sum_j\lambda_j\to\langle V^2\rangle/2$，得 (3)。一般维数只须用[高斯观测定位](localization.md#一个球体)，保持 $V^2$ 的期望，令 $e^{tV}$ 的期望不减。每个点的两平面坐标乘同一非负数，不会改变角区间。这一步不对降维前多项式或整函数声称相同的根分布。

取 $V=A+cB+B^\perp\sin\theta$。即使某点两窗重合，其合成向量的方向仍落在该角区间。由 (3)，
$$
          \log F_t(\theta)\le\tfrac12 t^2[K-2(1-c)q].
$$
另一方面，[总响应下界 (2)](reciprocal.md#总磁化)给出
$$
          \log F_t(0)\ge\frac{3K^2}D
                      \log\left(1+\frac{Dt^2}{6K}\right)
                       \ge\tfrac12 Kt^2-Dt^4/24 .
$$
这就证明 (1) 的右侧。

## 给定曲率的转角代价

对任意有限分量数及 $-1<c=\cos\theta\le1$，都有
$$
               \frac{F_t(\theta)}{F_t(0)}
                      \ge\left(\frac{1+c}2\right)^{2T(t)}.             \tag{4}
$$
仍可允许 (3) 中所述的平面外背景。

先在降维后的图上使用[两组端角的稳定多项式](../dimer-color/sphere.md#三分量的两种稳定多项式)。给第一组场标签角零，第二组角 $\theta$；这一步只要求平面两荷的稳定逼近、非负系数、总荷平衡和两荷交换对称。故 $F_t(\theta)/F_t(0)$ 是
$$
          \prod_j (1-p_j+p_j c),\qquad
                0\le p_j\le\tfrac12,\qquad\sum_jp_j\longrightarrow T(t)
$$
的极限。确实清除单项式后，关于 $e^{\mathrm i\theta}$ 的多项式各根在非正实轴，非零根两两互为倒数。由对称性及端角 Fourier 指数的整数性，$-1$ 的重数为偶数。每个因子的对数关于 $p_j$ 为凹函数，用 $0,1/2$ 两端的弦给出 (4)。

传回原图时，先把 $T=T(t)$ 作为已确定的实数。保持期望 $F_t''(0)+T F_t(0)=0$，并使 $F_t(\theta)-((1+c)/2)^{2T}F_t(0)$ 不增。这两项都是连续实读数的线性期望，故可用[观测定位](localization.md)。$F_t$ 为偶函数，且 $F_t(0)>0$，因此新图的曲率仍是 $T$。降维后的 (4) 便证明原图的 (4)。至此得到 (1)，再在右侧优化 $t$ 得 (2)。

## 三维临界正窗

对[端点重构](../continuity/endpoint.md)的零场态及其非负有限窗，固定窗口和 $t$ 后先取有限图到该态的极限，以上各式不变。窗口可包含随尺度选取的正标量定标。令 $f,g$ 分别支在两块直径 $O(R)$、间距至少 $c_1R$ 的格窗。在两窗之间取格点函数 $u$，第一窗上为零，第二窗上为一，支撑直径 $O(R)$，边差至多 $C/R$。例如在第二窗外按距离线性降至零。旋转各自旋 $\theta u_i$，将角差从场转到边上。对数配分的二阶导是指数二阶导的均值加一阶导的方差，故
$$
            T(t)\le\beta\sum_{ij\text{ 边}}(u_i-u_j)^2
                             \le C_{c_1,\beta}R .
$$
这一步无须有任何有限场曲率单调性。结合 (2)，得到**无条件**的尺度下界
$$
         \frac{-\kappa_4(X(f+g))}{\langle X(f+g)^2\rangle^2}
                      \ge\frac{c_2}R\left(\frac{q}{K}\right)^2 .        \tag{5}
$$
在两只同阶非负窗的极限交叉二点严格为正、各自二阶矩有界时，(5) 的右侧是 $1/R$ 阶。若针对该列窗口另能证明 $T(t_*)$ 一致有界，(2) 就给 $f+g$ 的严格归一化四阶亏损下界。由[正窗四点刚性](../dimer-hit/rigidity.md#定量检验的范围)可排除该列相应的非零高斯极限。该判据只处理有非零交叉二点的测试，不能用完全接触的二点核取得正的 $q$。

(5) 本身仍容许四阶亏损趋零。对一般 $N\ge5$，这里既未证明上述有限场曲率一致有界，也未证明它受全锁定环带曲率的常数倍控制。另一个不同的检验见[单一荷分配的高次下界](charge.md)，那里改用无源厚面净流压强。
