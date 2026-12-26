# 终点高斯输运的正交插值与雅可比余项

**研究推导，待复核。** 取[全部真边的高斯报告](fourth.md)，$N$ 为偶数，$J$ 是 $\mathbb R^N$ 上任意正交反对称矩阵。所有边共用同一 $J$。记 $x$ 和 $y$ 为 $00,11$ 两图的最终高斯读数，按平方欧氏代价作最优输运。每份读数的律为
$$
              x_e=\sqrt\beta(X_i+X_j)+G_e,\qquad e=ij,
$$
其中先按该图抽自旋，再取独立标准高斯。设
$$
          H_i=\sqrt\beta\sum_{e\ni i}x_e,\qquad
          K_i=\sqrt\beta\sum_{e\ni i}y_e .
$$

## 交比的上界

每边取 $0\le\tau_e\le\pi$，左端层所接各边为零，右端层所接各边为 $\pi$，两端层不相邻。内部每点取任意 $\tau_i\in[0,\pi]$，置 $\epsilon_i=\max_{e\ni i}|\tau_e-\tau_i|$。记 $U$ 为最优输运 $x\mapsto y$ 在下文意义下的正定导数。存在只依赖 $N,\beta$ 的正常数使
$$
\begin{split}
 q +\mathbb E\mathcal J(U)
 &+c\sum_{i\text{ 内部}}\sin^2\tau_i\,
          \mathbb E\frac{(|H_i|^2-|K_i|^2)^2}{(1+|H_i|+|K_i|)^3}\\
 &\le C\sum_{i\text{ 内部}}\epsilon_i^2
         + C\sum_{i\text{ 内部}}\sin^2\tau_i\,
                              \mathbb E|H_i\cdot J K_i|^2 .        \tag{1}
\end{split}
$$
$\mathcal J(U)\ge0$ 是下面的对数雅可比增量。按正交群平均 $J$，最后一个期望内的量可替换为
$$
                 \frac{|H_i|^2 |K_i|^2-(H_i\cdot K_i)^2}{N-1}.
$$
因为对固定非零 $K_i$，$J K_i$ 均匀分布在其正交补中相应半径的球面。若两份场逐点同线，即可取线性斜坡给 $q\le CS/n$。一般情形还须控制最后的异向项。

## 拆分读数

令 $R_e=\cos\tau_e I-\sin\tau_e J$，$A_e=(I+R_e)/2$，$B_e=(I-R_e)/2$，$A,B$ 为对应分块对角矩阵。构造两份候选读数
$$
                   F=Ax+By,\qquad G=Bx+Ay .
$$
其和不变，差作逐边正交变换，所以联合平方和保持。左端层的读数原样保留，右端层则交换。

给定 $U\succ0$，有
$$
 \begin{aligned}
 \mathcal J(U)
   &=\log\frac{\det(A+B U)\det(B+A U)}{\det U}\ \ge 0.             \tag{2}
 \end{aligned}
$$
先设所有角严格在两个端点之间。令 $Q=A^{-1}B$，即 $Q_e=\tan(\tau_e/2)J$。直接因式分解给出
$$
             e^{\mathcal J(U)}
           =\frac{\det(U+Q)\det(U^{-1}+Q)}{\det(I+Q)^2}.
$$
对角化 $U$ 后，$\det(U^s+Q)$ 展开为指数函数之和，各系数为该标架中 $Q$ 的主子式，因反对称性而非负。对数凸性即给断言。允许端点时按连续性取极限。两行列式各自为正，因在极限处乘积仍正，而内点处由分解均为正。以下把用 $J$ 和 $-J$ 的两式平均，(2) 的值不变。

## 变量替换的正则性

不必假定全局光滑输运。两份读数的律均有正光滑密度及有限二阶矩。按平方输运定理，取最优计划的满测子集，使 $y$ 是某凸函数 $\psi$ 在 $x$ 处的唯一梯度，同时 $x$ 是共轭函数在 $y$ 处的唯一梯度。该集合中两个不同的数对严格满足
$$
                      (x-x')\cdot(y-y')>0 .
$$
若取等号，则相加的两个凸支撑不等式分别为等号，导致 $y'$ 也属于 $\partial\psi(x)$。因此 $F,G$ 分别在这份满测集上单射。确实 $F=F'$ 迫每个块的两差向量正交，端点块中有一份差为零。$G$ 同理。

以 $z=(x+y)/2$ 参数化。由单调性 $x(z),y(z)$ 都是 Lipschitz 函数。可在全空间上用 $x(z)=\arg\min_w(\psi(w)+|w-2z|^2/2)$，$y(z)=2z-x(z)$ 定义。两者是凸函数的梯度，例如 $x(z)$ 是 $(\psi+|\cdot|^2/2)^*(2z)/2$ 的梯度。$z$ 的律绝对连续，因零测集在 Lipschitz 映射 $x(z)$ 下的像为零测集。两导数 $D x,D y$ 几乎处处对称半正定，和为 $2I$。在 $z$ 的律下又几乎处处均正定，因为导数奇异的集合按面积公式像为零测集。令
$$
                          U=D y(D x)^{-1}.
$$
两导数交换，故此矩阵正定对称。对 $x,y,F,G$ 分别用 Lipschitz 面积公式，后两图相对前两图的雅可比乘积比恰为 (2)。

把第 $ab$ 图的高斯积分写成
$$
        e^{\beta |E|}Z_{ab}=\int L_{ab}(x)\,dx,\qquad
        L_{ab}(x)=(2\pi)^{-N|E|/2}e^{-|x|^2/2+F_{ab}(x)},
$$
其中 $F_{ab}$ 为[终点对数配分](fourth.md#终点条件分布的变分)。用 $z$ 的实际概率密度作参考，在另外两图中分别代入 $F,G$。像可能不满，只给积分下界。两次 Jensen 后得到
$$
 q+\mathbb E\mathcal J(U)\le
      \mathbb E\log\frac{L_{00}(x)L_{11}(y)}{L_{01}(F)L_{10}(G)} . \tag{3}
$$
也可直接对两份下界密度的几何平均用 Cauchy 再用 Jensen。这样对数内只有 (2) 的非负项和可积的对数密度差，毋须分别假定四个对数雅可比都可积。右侧高斯项和端层项全消，余下只有每个内点的单点对数配分差。

## 单点曲率

记 $u(r^2)=\log\Phi_N(r)$，其中 $\Phi_N$ 是单点均匀球面律在长度为 $r$ 的实场下的配分。则
$$
       0<u'\le C_N,\qquad
       c_N(1+r)^{-3}\le -u''(r^2)\le C_N(1+r)^{-3}.                \tag{4}
$$
在场方向记坐标为 $X$，倾斜均值记为 $\mathbb E_r$。球面分部给
$$
      2u'(r^2)=\frac{\mathbb E_r(1-X^2)}{N-1},\qquad
      -4r(N-1)u''(r^2)=\operatorname{Cov}_r(X^2,X).
$$
条件于 $|X|$ 时第二个因子换成 $|X|\tanh(r|X|)$，故协方差严格为正。除以 $r$ 在零处有正极限 $\operatorname{Var}_0(X^2)$。$r\ge1$ 时用密度正比 $e^{rX}(1-X^2)^{(N-3)/2}$，得 $\mathbb E_r(1-X)^2\le C_N r^{-2}$，并且 $r(1-|X|)$ 落在 $[1/8,1/4]$ 和 $[1/2,3/4]$ 的概率各有一致正下界。可在 $X\ge0$ 上换元 $r(1-X)$，$X<0$ 的部分按指数尾处理。取两个独立副本作差，以上两段对协方差给 $c_N r^{-2}$ 下界，上界用 $X^2$ 的 Lipschitz 性即得。

以下只用场的矩界和上述代数，允许任意耦合的 $x,y$。压低指标，置
$$
  M=(H+K)/2,\qquad d_e=\sqrt\beta (x_e-y_e)/2,\quad
  d=\sum_{e\ni i}d_e,\quad D=\sum_{e\ni i}|d_e|,\qquad
  P=\sum_{e\ni i}\cos\tau_e\,d_e,\quad Q_*=\sum_{e\ni i}\sin\tau_e\,d_e .
$$
候选场为 $M\pm(P-JQ_*)$。取参照平方长度
$$
           z_\pm=|M|^2+|d|^2\pm 2\cos\tau_i\, M\cdot d .
$$
由 (4) 和强凹性在 $|H|^2,|K|^2$ 间的弦估计，
$$
  u(z_+)+u(z_-)\ge u(|H|^2)+u(|K|^2)
            + c_N\frac{\sin^2\tau_i\, (|H|^2-|K|^2)^2}
                          {(1+|H|+|K|)^3}.                          \tag{5}
$$
向实际平方长度作一阶 Taylor 展开，二阶余项用 (4) 的一致上界估计。记 $s=\sin\tau_i,\ \epsilon=\epsilon_i$。所用的四个误差界为
$$
 \begin{aligned}
 \big||P|^2+|Q_*|^2-|d|^2\big|&\le C\epsilon^2 D^2,\\
 |P\cdot JQ_*|&\le C\epsilon D^2,\\
 |P-\cos\tau_i\,d|&\le C(s\epsilon+\epsilon^2)D,\\
 |M\cdot JQ_*|&\le s|M\cdot Jd|+C\epsilon |M|D .
 \end{aligned}
$$
首式逐对用 $\cos(\tau_e-\tau_{e'})$，第二式用 $d\cdot Jd=0$。按 $\pm J$ 平均后一阶项中仅保留第一和第三条。第一条代价为 $C\epsilon^2 D^2$。第三条乘的系数是 $2(u'(z_+)-u'(z_-))$，绝对值至多 $C||H|^2-|K|^2|$。含 $s\epsilon$ 的部分用 Young 不等式吸收进 (5) 右端正项的一半，余下至多为 $\epsilon^2$ 乘 $1+|M|+D$ 的固定多项式。两份二阶余项按四个误差界的平方合计，除同类多项式误差外至多再付
$C s^2 |M\cdot Jd|^2=C s^2 |H\cdot J K|^2/4$。高斯读数的单边各阶矩一致有界，点度数至多六，故多项式的均值有统一上界。代入 (3) 即为 (1)。
