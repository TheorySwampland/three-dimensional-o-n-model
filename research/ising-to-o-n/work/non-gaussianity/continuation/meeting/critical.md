# 真桥在可积二荷纪录上的相遇和补偿条件

**研究推导，待复核。** 三维、最近邻、零场、单位球面，任意固定有限整数 $N\ge3$。取[续稿的周期磁化率端点及热力学极限](../README.md#阈值态与单位)。沿用[两条桥的配分差](pressure.md)的 $P,Q,m,d,K,W$，只用普通桥的真实时间和实际访问。用
$$
 z_i=s_i^1+\mathrm i s_i^2,\quad
 g_r=\nu(z_0\bar z_{re_1}),\quad
 b_r=\sqrt{\nu(z_0^2\bar z_{re_1}^2)},\quad Y_R=R^3 b_R^2.
$$
假定有无穷多个二进尺度满足，常数固定，
$$
       b_l\le C_0 (R/l)^\rho b_R\quad(1\le l\le R),
                         \qquad 1<\rho<3/2.                         \tag{1}
$$
此假设尚未对一般三维临界图证明。它蕴含 $Y_R\to\infty$。先给出该假设的一个推论，对四点不作假设。

## 真实独立相遇与同图增益

可取一个固定非负非零光滑紧支窗 $f$、一个与窗有坐标空带的固定小盒 $I$ 和 (1) 的无穷子列。取 $f$ 采样作两桥首尾的共同端窗，单色标准差归一。记 $K_I$ 为 $RI$ 内的共同访问点数。存在 $c_0,c_1,\lambda,c_2>0$，使每个充分大的子列半径及依赖半径的充分大偶周期体积都有
$$
 \boxed{\begin{aligned}
 P(K_I\ge c_0Y_R)&\ge c_1,\\
 d+Q(W>\lambda K+c_2)&\ge c_2 .
 \end{aligned}}                                                       \tag{2}
$$
第二行 $K$ 用全图共同点。若 $d$ 趋零，同图律必须以正概率产生超过全部共同点数固定倍数再加正常数的对数配分增益。若反过来能把该概率压到小于 $c_2$ 的固定数，就得到非高斯子列。这条推论不把宏观极限轨迹的相交当成微观命中。

### 在同一侧放好两端

为说明所需一访下界，稍改[四盒证明](../../twoplane/regular.md#只用带标签交换取得四盒差)的位置。该文的指数可取比 (1) 大的任一 $3/2<\rho'<3$，故 $X_R\asymp R^3 g_R$（$X_R$ 取该文复色单位），$g,b$ 在任何固定倍率处可比。取沿第一轴的四盒，中心依次为
$$
       x_0=0,\quad u_0=\alpha R e_1,\quad
       v_0=(1-\alpha)Re_1,\quad y_0=Re_1 .
$$
与所引原文相比，把 $v$ 放到 $y$ 的内侧。先取充分小的固定二进 $\alpha$，再取远小于 $\alpha$ 的固定二进比例盒宽，取半开盒。记四盒中的独立均匀平均为横线，$g=g_R,b=b_R$。以下 $C$ 用[带号标签](../../../large-charge/labelexchange.md)的约定，
$$
  H_{ij}(v)=C(2v-i-j),\quad
  F_{uv}=C(x-y+u-v),\quad J_{uv}=C(2x-2y+u-v).
$$
写 $G^z_{xy}=C(x-y),\ K^z_{xy}=C(2x-2y)$。$G^z_{xy}\asymp g,\ K^z_{xy}\asymp b^2$。短对 $xu,yv$ 均有 $G^z\ge c g/\alpha$，长对 $xy,uv,xv,yu$ 均有 $G^z\le Cg$，这里 $c,C$ 与 $\alpha$ 无关。用原文同样的轴值尺度比较和轴点邻域差分，短对方向反号不影响估计。由[空背景四标签三角式](../../../large-charge/labelexchange.md#三角不等式)，
$$
   \sqrt{F_{vu}}\ge\sqrt{G^z_{xu}G^z_{vy}}-\sqrt{G^z_{xy}G^z_{vu}},
    \qquad
   \sqrt{F_{uv}}\le\sqrt{G^z_{xy}G^z_{uv}}+\sqrt{G^z_{xv}G^z_{uy}} .
$$
因而 $F_{vu}-F_{uv}\gtrsim g^2$。

令 $L$ 为以下六项均值各除以 $gb$ 后的最大值，
$$
 H_{yv}(x),\ H_{yu}(x),\ H_{xu}(y),\ H_{xv}(y),\
                           H_{uv}(x),\ H_{uv}(y).
$$
它们都满足两普通端在同一侧。用[带背景六点式 (2)](../../../large-charge/labelexchange.md#三角不等式)，
$$
  \left|\sqrt{G^z_{xy}J_{uv}}-\sqrt{K^z_{xy}F_{uv}}\right|
       \le\sqrt{H_{yv}(x)H_{xu}(y)} .
$$
两主根均 $O(gb)$，由[分离多点界](../../twoplane/envelope.md#分离多点)。乘以两根之和，平均时用 Cauchy，再对调 $u,v$，得到
$$
           \overline{J_{vu}-J_{uv}}\ge gb^2(c-C L).                \tag{3}
$$

另一方面，取 $u,v$ 均匀混合的实色普通桥测度再除 $g$，记为 $\mu$。$T$ 为这条桥在 $x,y$ 两盒内的实际总时间。由一次标记式和 $L$ 的最后两项，
$\int T\,d\mu\lesssim L R^3 b$。有 $\int T^3d\mu\lesssim (R^3 b)^3$。确实以一枚光滑非负窗同时盖住 $u,v$ 两盒，仍与 $x,y$ 两盒各有坐标间隙。归一后其端权在所盖盒内至少是 $c/(R^3\sqrt g)$，故正测度支配 $\mu$ 的固定倍数，分别用[时间盒矩 (4)](../../symmetric/intersection.md#一访和高次时间)及[整个可积范围的说明](../../symmetric/shell.md#把高阶差分与正的局部平均合用)。由[单链次序恒等式 (3)](../../../large-charge/orderhit.md#单链的次序恒等式)，
$$
       \overline{|J_{vu}-J_{uv}|}\lesssim
          \frac g{R^6}\int T^2\,d\mu\lesssim gb^2\sqrt L .           \tag{4}
$$
确实，对两个互异点，给定配对图后各点时间独立，实际时间的条件均值为该文 $2P_x,2P_y$，两种次序之差以其和放大。以上可先在固定 $R$ 的大周期图进行，有限点矩取极限。由 (3)–(4) 有 $L\gtrsim1$。

在无穷子列上固定实现下界的一种三点关系。用一个光滑非负端窗盖住对应两普通端的盒，取相应双荷盒为 $I$，端窗与其留有固定坐标空带。由[普通链单时间式 (5)](../../traceaxis/active.md#普通链的绝对时间)及同样的归一化，
$$
                 \mathbb E_{\rm 单桥}\sum_{i\in RI} t_i
                                    \gtrsim R^3 b .
$$
独立时 $Z_I=\sum_{i\in RI}t_i u_i$ 于是有 $\mathbb E_P Z_I\gtrsim Y_R$。由[可积二荷纪录的独立相遇二阶矩 (2)](../../symmetric/shell.md#结论)，$\mathbb E_P Z_I^2\lesssim Y_R^2$。Cauchy 给 $P(Z_I\ge c_0Y_R)\ge c_1$。$K_I\ge Z_I$，得 (2) 首行。这里没有用补点。

### 留下超过共同点费用的增益

取[配分差 (5)](pressure.md#先给定步列)中的常数 $c$。任取 $0<\lambda<c$，$v>0$，在 $W\le\lambda K+v$ 上由密度公式及条件可行概率，
$$
          m Q(W\le\lambda K+v)\le e^v\,\mathbb E_P e^{-(c-\lambda)K}.
                                                                        \tag{5}
$$
取 $\lambda=c/2$，由首行右边期望至多 $1-c_1/2$ 于充分大的尺度。选 $v=c_2$ 充分小使 $e^{c_2}(1-c_1/2)\le1-c_2$ 即得 (2) 次行。

## 给定整个第一条桥后

上述增益还有一个保留历史的形式。以下 $t$ 代表第一桥的全部资料，$\mu_1$ 为原单桥概率，$Q_t$ 为给定第一桥后的同图第二桥概率。设
$$
       L(t,u)=\sum_i t_i^\kappa\,\mathbf1_{\{u_i>0\}} .
$$
存在固定 $\lambda',\delta'>0$，若同一列上 $d\to0$，则大尺度有
$$
 \boxed{\quad
 \mu_1\{t:\ Q_t(W>\lambda' L(t,u)+\delta')\ge\delta'\}
                                            \ge\delta' .\quad}      \tag{6}
$$
其中 $Q_t$ 可直接按剩余平方半径 $\mathbf1-t$ 抽桥，端窗不变，再按新质量归一。没有按未归一余图质量筛选第一桥。

确实，令 $U(t)$ 为余图上仍用原方差单位的单桥总质量，则 $m\,dQ_1=U(t)d\mu_1$。由[余图同窗方差的线性界 (6)](../../plateau/affinity.md#同窗方差的线性界)，
$\int(U-1)^2d\mu_1\le C d$。给定第一桥及第二桥步列，第二桥在原图单独抽取时间时，任一访问点 $i$ 的时间超过 $1-t_i$ 的条件概率至少 $e^{-2B}t_i^\kappa$，由[单点 Beta 比较](pressure.md#先给定步列)。取 $\lambda'=e^{-2B}/2$，同 (5) 有
$$
 U(t)Q_t(W\le\lambda' L+v)\le e^v\int e^{-\lambda' L(t,u)}d\mu_1(u).
                                                                        \tag{7}
$$
独立抽两步列时，条件于这两步列，第一条桥在 $K_I$ 个共同点中的每一点都有条件概率至少 $p=e^{-2B}2^{-\kappa}$ 使 $t_i>1/2$。给过往各点时间后此下界仍成立。故这些点中满足条件的数目随机支配 $\operatorname{Binomial}(K_I,p)$，可用逐个条件分位数耦合。由 (2) 首行及 $Y_R\to\infty$，$\mathbb E_P e^{-\lambda' L}\le1-c_3$，其中 $c_3>0$ 固定。于是概率至少 $c_3/2$ 的第一桥使 (7) 右侧的积分至多 $1-c_3/2$。舍弃 $U<1-c_3/4$ 的 $o(1)$ 例外后取充分小的 $v=\delta'$ 即得 (6)。

(2) 和 (6) 都允许 $K$ 或 $L$ 很小的同图样本也贡献配分增益。没有证明该增益的上界，因而没有排除 $d\to0$。
