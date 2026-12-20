# 带符号读数的全阶累积量比较

## 定理

给定任意有限零场铁磁单位球面图，$N\ge2$。取 $f_i\ge0$ 及 $h_i\in\mathbb R^N$，满足 $|h_i|\le f_i$。置
$$
                   X_f=\sum_i f_i s_i^1,\qquad
                   Y_h=\sum_i h_i\cdot s_i .
$$
记 $\kappa_j$ 为实累积量。若所有 $h_i$ 落在同一个真线性子空间中，则对每个 $k\ge1$ 都有
$$
 \boxed{\quad
       |\kappa_{2k}(Y_h)|
                   \le (-1)^{k-1}\kappa_{2k}(X_f) .
       \quad}                                                        \tag{1}
$$
尤其适用于任意带符号的单分量窗口。单分量带符号版本也适用于 Ising。对任意满秩向量场，上式右侧乘 $2^{2k-1}$ 后成立。所有奇数阶自动为零。这些估计也传到任意局部弱极限。

## 三元矩阵束

把第一轴记为时间坐标，其余记为空间坐标。记 $s_i=(X_i,V_i)$。用[任意分量球面的锥管稳定逼近](../../continuity/cone-source.md#实铁磁图)，保留齐次化变量 $w$。取严格正的 $f$，另给一组实数 $a_i$ 及实空间向量 $b_i$，满足
$$
                         |a_i|+|b_i|\le f_i .
$$
在每点对时间与空间的多项式变量代入
$$
               x f_i+y a_i,\qquad y b_i .
$$
用 $P(x,y,w)$ 记所得的实齐次多项式。在 $w=1$ 时经常数项归一化，它在复紧集上趋于
$$
        \mathbb E\exp\left[-\mathrm i x X_f
              +y\sum_i(-\mathrm i a_i X_i+b_i\cdot V_i)\right].
$$
每个 $P$ 沿 $(1,0,0)$ 双曲，因为 $f$ 点点严格正。最高齐次项为各单点 Lorentz 二次型幂的乘积，故 $P(1,0,0)\ne0$，且 $P(1,y,0)\ne0$ 于 $|y|<1$。

由 [Lewis、Parrilo 与 Ramana 证明的 Lax 定理](https://arxiv.org/abs/math/0304104)，存在实对称矩阵 $B,C$ 使
$$
              P(x,y,w)=P(1,0,0)\det(xI+yB+wC).
                                                                         \tag{2}
$$
$P(1,y,0)$ 的无零性给 $\|B\|_{\rm op}\le1$。由 $P(0,0,1)$ 趋于非零值或可归一到一，略去开头的逼近后 $C$ 可逆。对不同的测试方向分别应用 (2)，不要求共同的行列式表示。

## 累积量

写 $D=C^{-1}$。对行列式作对数级数，分别从 $P(0,y,1)$ 与 $P(\mathrm i x,0,1)$ 读取 $2k$ 阶累积量，得到
$$
            -(2k-1)!\operatorname{Tr}(DB)^{2k},\qquad
           (-1)^{k-1}(2k-1)!\operatorname{Tr}D^{2k}.
$$
第一项允许复读数。由 Schatten 范数的 Hölder 不等式，
$$
        |\operatorname{Tr}(DB)^{2k}|
         \le\|DB\|_{2k}^{2k}\le\|D\|_{2k}^{2k}=\operatorname{Tr} D^{2k}.
$$
取极限即得 $\sum_i(-\mathrm i a_i X_i+b_i\cdot V_i)$ 的比较。若所有 $h_i$ 落在同一真子空间，转动坐标使其位于空间部分，取 $a=0$ 得 (1)。若有 $f_i=0$，给每个 $f_i$ 加任意小的正数后取极限。

对 Ising 只须时间方向，取 $b=0$ 再把第一读数乘 $\mathrm i$。所需逼近也可从上述锥管构造直接读出，单点取形状参数 $1/2$ 得到 $\cos x$ 的负二次参数 Laguerre 逼近，每条边的微分指数用
$-\partial_i\partial_j=-[(\partial_i+\partial_j)^2-(\partial_i-\partial_j)^2]/4$，按[波算子闭包](../../continuity/cone-heat.md#陈述)保双曲。乘 $\mathrm i$ 不改变偶阶累积量的模。

## 满秩与定量余项

对任意 $h_i=(a_i,b_i)$，记 $A=\sum a_i X_i,\ B_0=\sum b_i\cdot V_i$。对每个实 $\theta$，有
$$
  |\sin\theta|\,|a_i|+|\cos\theta|\,|b_i|\le f_i.
$$
故实三角多项式
$$
            Q(\theta)=\kappa_{2k}(\cos\theta B_0-\mathrm i\sin\theta A)
$$
的绝对值不超过 (1) 的右侧。这里 $Q$ 实且偶，因为反射全部第一坐标使 $A$ 变号而 $B_0$ 不变。$\cos(2k\theta)$ 的系数等于
$2^{1-2k}\kappa_{2k}(Y_h)$。把 $Q(j\pi/(2k))$ 乘 $(-1)^j$ 后对 $0\le j<4k$ 取平均，恰好得到这个系数，证明满秩的估计。

令 $\mathcal D=-\kappa_4(X_f)$，$\delta=\sqrt{\mathcal D/6}$。由
$\operatorname{Tr} D^{2k}\le(\operatorname{Tr} D^4)^{k/2}$ 得
$$
               |\kappa_{2k}(Y_h)|\le (2k-1)!\,c^{2k}\delta^k
                                 \qquad(k\ge2),
$$
其中真子空间情形 $c=1$，任意情形 $c=2$。因此当 $c^2 |z|^2\delta<1$，
$$
   \left|\log\mathbb E e^{z Y_h}
                -\frac{z^2}2\mathbb E Y_h^2\right|
       \le \frac{c^4|z|^4\delta^2}{4(1-c^2|z|^2\delta)} .
$$
所取对数在零处为零。估计的级数在所给圆盘收敛，取指数后由解析延拓与原矩母函数相同，因而同时保证圆盘内无零点。对任何有限组测试，若每个向量场的逐点模都受同一个 $f$ 控制，实线性组合只需按系数绝对值之和放大 $f$。故一列 $\mathcal D\to0$ 和协方差收敛直接给出这组读数的联合高斯极限。

## 复平面上的全局上界

若 $h$ 落在公共真子空间，写 $\sigma^2=\mathbb E Y_h^2$，则对每个 $z\in\mathbb C$ 有
$$
      \boxed{\quad
          |\mathbb E e^{z Y_h}|
             \le\exp\left(\frac{\sigma^2}2\Re(z^2)
                         +\frac{\mathcal D}{24}|z|^4\right).
          \quad}                                                      \tag{3}
$$
同样适用于 Ising 的任意带符号实列。还可取
$$
             Y=a X_f+b\sum_i B_i\cdot V_i,\qquad
              |B_i|\le f_i,\quad a,b\in\mathbb R,\quad a^2+b^2\le1 ,
$$
此时按这个 $Y$ 计算方差，并保持同一个 $\mathcal D$。这个版本在 $N=2$ 也可让所用方向张满整个平面。

事实上，在上述矩阵束中让第二个方向纯空间，得
$M=D(\mathrm i a I+b B)$，第一方向与第二方向均已按外场配分的变量换元。因 $B$ 为实对称收缩，
$\|\mathrm i a I+b B\|_{\rm op}\le1$。单个逼近的矩母函数是 $\det(I+z M)$，它是偶函数，来自初始各单点的偶性和耦合微分均为偶次。故平方为 $\det(I-z^2 M^2)$。对每个复数 $\lambda$ 有
$$
        \log|1-\lambda|\le-\Re\lambda+\tfrac12|\lambda|^2,
$$
由模平方和 $\log(1+x)\le x$ 即得，零点处按负无穷解释。对 $z^2 M^2$ 的各本征值应用，并以 Hilbert–Schmidt 范数平方控制所有本征值模平方之和，得
$$
    \log|\det(I+zM)|
        \le-\tfrac12\Re[z^2\operatorname{Tr}M^2]
              +\tfrac14 |z|^4 \|M^2\|_{\rm HS}^2 .
$$
这里 $\|M^2\|_{\rm HS}^2\le\|M\|_4^4\le\operatorname{Tr} D^4$。取极限即为 (3)。对 Ising 或纯时间的带符号读数改用 $M=\mathrm i D B$ 即可。

例如取[双窗](pencil-angle.md)中的 $f=u+v,\ B_i=(u_i-v_i)e_2$，$a=\cos(\theta/2),\ b=\sin(\theta/2)$，记 $q=\mathbb E X_u X_v$。将两条射线同时转到中线两侧后，由 (3) 有
$$
       \log F_t(\cos\theta)
            \le\frac{t^2}2\left[\mathbb E X_f^2-2(1-\cos\theta)q\right]
                        +\frac{\mathcal D t^4}{24}.
$$
其中 $\theta$ 可为任意实角，$F_t(c)$ 按夹角余弦记自变量。

对任意满秩 $h$，(3) 的四次项乘 $16$ 后也在整个复平面成立。将 $Y_h=A+B_0$ 按前面的时间轴和空间部分分开，令
$$
         Y(w)=A+B_0+w(B_0-A),\qquad
         J(w)=\mathbb E\exp(zY(w))
                         \exp\left(-z^2\mathbb E[Y(w)^2]/2\right).
$$
当 $w=e^{-2\mathrm i\theta}$ 时，
$Y(w)=2e^{-\mathrm i\theta}(\cos\theta B_0+\mathrm i\sin\theta A)$。
括号内正是上文的收缩方向，允许时间部分乘虚数。对这一方向用同样的偶行列式论证，其二次项恰为双线性的 $\mathbb E[Y(w)^2]$，故
$$
                   |J(w)|\le\exp(16\mathcal D|z|^4/24)
                                          \qquad (|w|=1).
$$
$J$ 在 $w$ 上整，最大模原理给出 $w=0$ 的同一估计。这种延拓不要求各边界点的矩阵束共同实现。

## 一维分布误差

对 (3) 适用的任何实读数 $Y$，设 $\sigma^2=\mathbb E Y^2>0$，$\varepsilon=\mathcal D/\sigma^4$，$\Phi$ 为标准正态分布函数。则绝对常数 $C$ 满足
$$
        \sup_x\left|\Pr\{Y/\sigma\le x\}-\Phi(x)\right|
                         \le C\sqrt{\varepsilon}.                      \tag{4}
$$
只须证明 $0<\varepsilon\le1$。令 $\varphi(t)=\mathbb E e^{\mathrm i tY/\sigma}$。由 (3) 有
$$
      |\varphi(t)|\le e^{-t^2/4}\qquad
                (|t|\le T=\sqrt{6/\varepsilon}).
$$
另一方面，前述按累积量求和的界对 (3) 所列附加读数也适用，因同一个 $M$ 仍满足 $\|M\|_{2k}\le\|D\|_{2k}$。故对一个充分小的绝对常数 $c>0$，
$$
       |\varphi(t)-e^{-t^2/2}|
             \le C\varepsilon t^4 e^{-t^2/2}
                     \qquad (|t|\le c\varepsilon^{-1/4}) .
$$
将两式分别用于外区间和内区间，得到
$$
       \int_{-T}^{T}\frac{|\varphi(t)-e^{-t^2/2}|}{|t|}\,dt
                       \le C\varepsilon .
$$

为说明去平滑的步骤，令 $W$ 的密度正比于
$(\sin(x/4)/(x/4))^4$。该律对称，有有限一阶绝对矩，其特征函数支撑在 $[-1,1]$，由四个区间指示的卷积即得。将两个分布函数的差 $H$ 同时按 $W/T$ 平滑。Fourier 反演给
$$
     \sup_x|\mathbb E H(x-W/T)|\le C\varepsilon ,
$$
因为平滑后密度差的 Fourier 变换除以 $\mathrm i t$ 后绝对可积，反演给出的原函数在负无穷处为零。固定 $a>0$ 使 $\Pr(W>a)\le1/4$。若 $\sup H=\|H\|_\infty$，在 $H(x)$ 接近上确界的点考虑 $\mathbb E H(x+(a-W)/T)$。在 $W\le a$ 上，由第一分布函数不减及 $\Phi$ 的有界密度，
$$
             H(x+(a-W)/T)\ge H(x)-C(a+|W|)/T .
$$
在余下部分用 $-\|H\|_\infty$。于是平滑后上确界至少为 $\|H\|_\infty/2-C/T$。若负侧的绝对值更大，改在 $x-(a+W)/T$ 用同样论证。结合前式证明 (4)。

对任意满秩 $h$ 同样有 (4)，只需在证明中把 $\varepsilon$ 换成 $16\varepsilon$ 并相应放大绝对常数。因为复平面界已如上延拓，内区间的累积量估计则由满秩版本给出。

## 固定维联合误差

更一般地，取 $m$ 个实读数组成 $Y\in\mathbb R^m$，协方差为 $I_m$。每个读数的各点向量模都受同一 $f_i$ 控制，允许各分量向量张满整个自旋空间。以 $\gamma_m$ 表示标准高斯律。则
$$
 \boxed{\quad
   W_1(\operatorname{Law}(Y),\gamma_m)
     +\sup_{K\ {\rm convex}}
       |\Pr(Y\in K)-\gamma_m(K)|
                            \le C_m\sqrt{\mathcal D} .
        \quad}                                                       \tag{5}
$$
$W_1$ 用欧氏代价，集合取凸 Borel 集。非退化但未白化的读数可先作线性变换，相应调整控制窗。

只需处理小的正 $\mathcal D$。每个单位方向均受 $\sqrt m\,f$ 控制，四阶量相应乘 $m^2$。故前节对特征函数的两个区间估计对方向一致。取中心对称的 Schwartz 概率密度 $\psi$，其 Fourier 变换支撑在欧氏单位球。可取一个非零实偶光滑函数，支撑在半径 $1/2$ 的球内，将 Fourier 逆变换平方再归一。令 $W$ 为该律的独立变量，$\epsilon=C_m'\sqrt{\mathcal D}$，其中 $C_m'$ 足够大。则 $Y+\epsilon W$ 与独立的 $G+\epsilon W$ 有密度，$G\sim\gamma_m$，并且密度差的一致范数为 $O_m(\mathcal D)$。确实反演积分只到半径 $1/\epsilon$；内区间的差有 $C_m\mathcal D |\xi|^4 e^{-|\xi|^2/2}$ 控制，外区间用两项各自的高斯衰减。

在半径 $R=C_m''\sqrt{\log(1/\mathcal D)}$ 的球外，两平滑律带权 $1+|x|$ 的尾质量均为 $O_m(\mathcal D)$。对 $Y$ 的坐标用 (3) 的满秩版本，把实参数取 $R$ 的一个小常数倍作指数估计，便有
$\Pr(|Y|>R/2)\le O_m(\mathcal D^4)$，再用已知二阶矩。高斯项相同，$\epsilon W$ 的尾则用固定高阶矩。因此密度差的带权一范数为
$O_m(\mathcal D(1+R)^{m+1})=O_m(\sqrt{\mathcal D})$。将重合部分相同配对，其余质量任意耦合，就给出平滑律的 $W_1$ 上界。去掉平滑只需再加 $2\epsilon\mathbb E|W|$，证明第一项。

对凸集，记 $K^{+r}=K+[-r,r]^m$，$K^{-r}$ 为平移闭立方体后仍包含在 $K$ 中的中心。先用闭凸集，或由内紧外开的逼近处理边界。高斯律满足
$$
           \gamma_m(K^{+r})-\gamma_m(K^{-r})\le C_m r .
$$
依次沿坐标轴分别膨胀、侵蚀，每次对固定其它坐标后的一个区间操作，利用一维正态密度有界即可。

令 $\Delta$ 为 (5) 左边的凸集上确界。固定 $a$ 使 $\Pr(|W|>a)<1/4$。若某个 $K$ 上原律之差接近 $\Delta$，就在平滑后的 $K^{+a\epsilon}$ 上比较。当 $|W|\le a$，将该集合反向平移 $\epsilon W$ 后包含 $K$，且其高斯质量至多为 $\gamma_m(K)+C_m\epsilon$。余下情形的差至少为 $-\Delta$。若相反方向的差接近 $\Delta$，改用 $K^{-a\epsilon}$，则反向平移后包含 $K^{-2a\epsilon}$ 且包含于 $K$。若 $K$ 非闭，正向上界可取闭包，负向上界可取内部，低维凸集的高斯质量为零，开集的侵蚀也可经稍大的闭立方体处理。因此平滑律的总变差至少为 $\Delta/2-C_m\epsilon$。结合带权一范数上界得到 (5)。
