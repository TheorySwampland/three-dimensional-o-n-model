# 用内白表的一次两维后验保留外端信息

**条件原格定理，研究推导待复核。** 采用[两色密度估计](density.md)的三维最近邻零场自由 XY、$\beta_\chi$、W、H、$R=Bs$、$e=D_2-\Delta$。$Y$ 是 $Q_s$ 内的整张 $t/\chi_s$ 白报告或其任意固定私有处理，$Z$ 为 $\partial Q_R$ 上的全部真角。$T,D$ 可联合读取 $Z$ 和更外部的自旋，另用私有随机数。对每个充分大的 $B$ 以及任意固定 $t=t(B)$，下列结论对所有充分大的 $s$ 一致成立，常数不依赖于 $B,t$ 或外端处理。

## 一次后验

取[正弦内外窗 (1)](reading.md#观测和系数)的远窗 $H=(H^1,H^2)$ 与确定的校准数 $\kappa$。只保留
$$
                   M=m(Y)=\kappa^{-1}E[H\mid Y] .
$$
它是 $Y$ 的两维函数，不另读远窗的实际输入。任取 $\epsilon>0,K>0$，有
$$
 \boxed{\quad
     I(Y:T\mid D,M)\le
           \min\left\{C B^{-2e},\
              C_\epsilon B^{-2e+\epsilon} I(Z:T\mid D)
                                      + C_{\epsilon,K} B^{-K}\right\}.
 \quad}                                                             \tag{1}
$$
第二项将遗漏的信息改用一次稀有的原格外壁支付，指数可严格大于 $D_2$。若没有正则历史，式中第一项仍无小幂损失。

若 $Y$ 取完整白表且 $t\ge1$，置
$$
                   c=E M_1^2,\qquad \xi=M/\sqrt c .
$$
这时 $c$ 有统一正常数上下界，$E[\xi\xi^{\mathsf T}]=I_2$，而且
$$
 \boxed{\quad
    \left|I(Y:T\mid D)-
        \tfrac12 E\big| E[\xi\mid T,D]-E[\xi\mid D]\big|^2\right|
                                              \le C B^{-2e}.
 \quad}                                                             \tag{2}
$$
下面所有相对熵用自然对数。本页保留后验本身的连续值，测量给定它以后整张原表的剩余信息。另有[有限字母](../replica/letter.md)的比较。

## 近似密度的两个单位

令 $P=\mathcal L(Y)$，$\mu=\mathcal L(Z)$，$k_z=d\mathcal L(Y\mid Z=z)/dP$，$v(z)$ 按内窗给定 $Z$ 的均值取。按[两种测试单位 (1)](density.md#结论)，有对任意大 $J$ 的分解
$$
             k_z(y)=1+v(z)\cdot m(y)+b(z,y)+u(z,y),\qquad
              \|b\|_2\le C_J B^{-e},\quad
              \|u\|_1\le C_J B^{-J}.                               \tag{3}
$$
范数用 $\mu\otimes P$。确实令 $w=k-1-v\cdot m$。对有界 $g(z,y)$ 用该式逐 $z$ 估计再取 Cauchy，有
$$
         \left|\int g w\right|\le C_A
                           (B^{-e}\|g\|_2+B^{-A}\|g\|_\infty).
$$
把 $w$ 截在 $\pm B^{A/2}$ 内得 $b$，记 $u=w-b$。代入 $g=b$，左边等于 $\|b\|_2^2+B^{A/2}\|u\|_1$，取 $A>2J+4$ 即得 (3)。

另有
$$
       \|k\|_{3/2}\le C,\qquad
          \|m\|_{L^p(P)}+\| B^\Delta v\|_{L^p(\mu)}\le C_p
                                                         \quad(1\le p<\infty).
                                                                    \tag{4}
$$
首项由[真实边缘的三半阶矩 (2)](../../ising-ii/compact.md#真实边缘下的可积性)及中间切口的固定比例支配，再对私有通道使用 Jensen。其余由[两色系数 (2)–(3)](reading.md#结论)。只需各式中用到的有限组 $p$，相应地选 $s$ 的门槛。

## 剩余信息的绝对界

取[截断仿射密度 (2)](density.md#结论)的 $r_z$，固定截断指数 $\delta=\Delta/4$，故 $1/2\le r_z\le 3/2$。改写 (3) 为 $k=r+b+u'$，由 (4) 仍有 $\|u'\|_1\le C_J B^{-J}$，只须用足够高的固定阶。于是
$$
                    E_\mu D(k_zP\Vert r_zP)\le C B^{-2e}.          \tag{5}
$$
给出从有号误差到熵的步骤。令 $k'=(r+b)_+$，则 $\|k-k'\|_1\le\|u'\|_1$，$\|k'\|_2\le C$。用
$$
       |x\log x-y\log y|
           \le C |x-y|^{1/2}(1+x^{3/4}+y^{3/4})\quad(x,y\ge0)
$$
和 (4)，$x\log(x/r)-(x-r)$ 的积分从 $k$ 换成 $k'$ 至多损失 $C_J B^{-J/2}$。在 $k'$ 上该函数至多为 $(k'-r)^2/r\le 2 b^2$。取 $J>4e$ 证明 (5)。因为 $r_z$ 只读 $m(y)$，按 $M$ 作相对熵分解，左侧至少为 $I(Y:Z\mid M)$。由 $Y-Z-(D,T)$ 及 $M$ 是 $Y$ 的函数，$I(Y:T\mid M,D)\le I(Y:Z\mid M)$。这给 (1) 第一项。

## 混合输入下只计没有传给后验的部分

若在所有允许的 $z$ 上均有
$\int(\sqrt{k_z}-\sqrt{r_z})^2\,dP\le w$，则对任意输入先验，
$$
                    I(Y:T\mid D,M)\le C w\, I(Z:T\mid D).           \tag{6}
$$
此段 $m,r$ 始终按原来实验定义，不因先验而变。按[两通道比较](../transmission/compare.md#平方响应比较)在一份混合输入律 $\pi$ 上取中心化方向 $f(z)$，$\|f\|_{L^2(\pi)}=1$。上划线表示对 $\pi$ 平均。记
$$
          F(y)=\frac{\overline{fk_z}(y)}{\bar k(y)},\qquad
          F_0(y)=\frac{\overline{fr_z}(y)}{\bar r(y)} .
$$
在零分母处置零。$|F_0|\le3$ 且它只读 $M$。从实验 $Y$ 改成 $M$，Fisher 二次型的损失为 $F$ 减去给定 $M$ 后自身条件均值的均方，至多
$$
                   \int \bar k\,|F-F_0|^2\,dP\le C w .             \tag{7}
$$
为证后式，先在 $\bar k\ge1/4$ 上用
$$
         \bar k(F-F_0)=\overline{(f-F_0)(k_z-r_z)} .
$$
拆平方根差和和，作 Cauchy 后平方根和的平方均值至多 $2(\bar k+\bar r)\le C\bar k$，另一因子用 $(f-F_0)^2\le C(f^2+1)$ 即可。余区 $D_0=\{\bar k<1/4\}$ 上，用 Hellinger 平方的联合凸性及 $\bar r\ge1/2$ 得 $P(D_0)\le Cw$，故每个 $k_z$ 在 $D_0$ 的积分亦至多 $Cw$。由 $\bar k F^2\le\overline{f^2 k_z}$ 证明 (7)。

对两份先验的线性插值取导数方向，积分 (7)，再分别以给定 $D$ 与给定 $(D,T)$ 的输入律代入并平均，恰给 (6)。这是[相对熵二阶积分](../transmission/compare.md#任意输入先验和坏集)同时用于 $Y,M$，两项之差由链式法则识别。可先限制右侧有限的情形，其余情况平凡。

取 $w=B^{-2e+\epsilon}$。在原输入按该条件分好坏，由[平方 Hellinger 的全部固定阶](density.md#结论)，坏集概率小于任意预定负幂。先给好坏指示，增加的代价至多为其熵。在好集条件下用 (6)，乘回概率时，$I(Z:T\mid D)$ 无须增大，因好坏由 $Z$ 决定。在坏集条件下可用该条件下的 $I(Y:Z)$。乘回概率后，至多为
$$
                 \int_{\text{坏集}} k_z\log k_z\,dP\,d\mu ,
$$
这是给输出选原来的边缘参考。由 (4) 和 Hölder 可令其小于任意指定负幂，得到 (1) 第二项。

## 两维归一

现取整张白表且 $t\ge1$。内部两色各自反射和互换给 $E M=0$，$E[MM^{\mathsf T}]=cI_2$，$M$ 的全部三阶矩为零。上界由 (4)。置
$$
            F(Y)=\frac1{\sqrt{t}\,s^{3/2}}\sum_i f(i/s)Y_i^1 ,
$$
其中 $f$ 是正弦校准所用的窗。它等于 $U_s^1$ 的正弦内磁窗在乘小常数 $\eta$ **之前**的值加一份独立方差 $\le C/t$ 的高斯。故 $\|F\|_2\le C$。按[校准项的 Wick 展开](reading.md#两色系数和单镜)，$E[F H^1]\ge c_1 B^{-\Delta}$，因为此次只用远端的正弦展开即可。因此 $E[FM_1]=E[F H^1]/\kappa\ge c_2>0$，Cauchy 给 $c$ 的下界。

## 熵的首个系数

取 $X=D$ 或 $X=(D,T)$。将 (3) 在给定 $X$ 后对 $z$ 平均，记
$$
       k_X=1+h_X+b_X+u_X,\qquad
            h_X(y)=E[v\mid X]\cdot m(y).
$$
各项相应的范数界按 $\mathcal L(X)\otimes P$ 仍成立。令 $\psi(a)=(1+a)_+\log(1+a)_+-a$，则
$$
          \left|\psi(a+b)-\tfrac12 a^2-ab+\tfrac16 a^3\right|
                                            \le C(a^4+b^2).
$$
在 $|a|,|b|\le1/4$ 作 Taylor 展开并用 $|a|^2|b|\le(a^4+b^2)/2$，其余区域用二次增长即可。把 $k_X\log k_X-(k_X-1)$ 的积分换成 $\psi(h_X+b_X)$，如 (5) 只付 $O_J(B^{-J/2})$，允许线性项另付 $\|u_X\|_1$。三次项积分为零，四次项至多 $C B^{-4\Delta}$。因此
$$
              I(Y:X)=\tfrac12 \|h_X\|_2^2
                     +\int h_X b_X+O(B^{-2e}).                     \tag{8}
$$
这里用了 $4\Delta>2e$。


$\xi_1,\xi_2$ 是 $L^2(P)$ 中两个正交单位向量，$h_X$ 在其张成内。令 $r_X=b_X+u_X$，则
$$
 \tfrac12 E|E[\xi\mid X]|^2
    =\tfrac12\|h_X\|_2^2+\int h_X r_X
                 +\tfrac12 E\left|\int \xi r_X\,dP\right|^2 .
$$
末项由[二阶测试单位 (1)](density.md#结论)取 $g=\xi_i$ 后作条件 Jensen 即至多 $C B^{-2e}$，因 $\|\xi\|_\infty\le C B^\Delta$ 而 $A$ 可充分大。又 $\|h_X\|_\infty\le C B^\Delta$，所以把 $r_X$ 换成 $b_X$ 算中间一项只付 $O_J(B^{\Delta-J})$。与 (8) 比较，得到 $I(Y:X)=\tfrac12 E|E[\xi\mid X]|^2+O(B^{-2e})$。对两种 $X$ 相减即得 (2)。
