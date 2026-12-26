# 二次磁词的扩盒响应检测四点自旋二

**条件定理，研究推导待复核。** 延续[二次平移响应](quadratic.md)的设定。只要求 $\beta_\chi$ 零场自由 XY 的某条收敛列二点无接触、为分量幂核 $|x-y|^{-q}$，$1<q=2\Delta<2$，且分离四点共形。下面给出一个**只测二、四点**的充分条件，使[自旋二系数](diagonal.md#模板和四磁腿量) $B>0$。于是[四点升级](../mirror/scalar.md)给全部磁矩与场律共形。不预设高阶伸缩律、非零应力或有噪磁场的条件期望估计。

## 两个有限矩阵

沿用 $Z_{ij},\Pi_D,\Xi(u)$。$Q_l=[-l,l]^3\cap\mathbb Z^3$。最简单的检验为
$$
 \epsilon_l=\|(\Pi_{Q_{32l}}-\Pi_{Q_l})
                     \Xi(e_1\mathbf1_{\{0\}})\|_2,\qquad
             \sum_{l=1,2,4,\ldots} l^4\epsilon_l<\infty .
                                                              \tag{1}
$$
这里及下文只取二幂 $l$。每个平方差等于两个有限盒上 $r^t C^{-1}r$ 的差，$C$ 是本盒无序二点词含重合对的中心协方差矩阵，$r$ 为[平移响应 (1)](quadratic.md#二次型和它的表示向量)的右边。由副本公式，只需原磁场的二、四点有限窗读数，先固定盒再送格距即可。

可用以下较弱的检验。取一维指标 $\mathbf1_{[-1/2,1/2]}$ 的四重自卷积，在三方向取张量积 $\chi$。则 $\chi\in C^2$，支撑在 $[-2,2]^3$，有
$$
   \sum_i\chi(i/l)=l^3,\qquad
   \chi(x/2)=\sum_{w\in Q_2}a_w\chi(x-w),\quad
   a_w=\prod_{b=1}^3\frac18\binom{4}{2+w_b},\qquad \sum_w a_w=8 .
$$
两式分别由单位格平移和为一和一维区间二分得到。置 $D_l=Q_{4l}$，$D_l\subset D_{2l}-lw$。定义
$$
\begin{split}
   A_{l,w}(u)&=(\Pi_{D_{2l}-lw}-\Pi_{D_l})
                          \Xi(\chi(\cdot/l)u),\\
   \rho_l&=\max_{a,w}\sup_{\xi\in\mathbb R^3}
       \frac{\|A_{l,w}(e_a e^{\mathrm i\xi\cdot(\cdot)/l})\|_2}{1+|\xi|}.
\end{split}
$$
可只在 $[-\pi l,\pi l]^3$ 上取上确界。充分条件为
$$
                       \sum_l l\rho_l<\infty.                   \tag{2}
$$
确实对 $i\in Q_{2l}$ 有 $i+Q_l\subset D_l\subset D_{2l}-lw\subset i+Q_{32l}$，故由正交投影和立方对称性 $\rho_l\le l^3\epsilon_l$。若二腿径向能量在三的右侧有正谱隙，还可把 (2) 放宽为
$$
               \liminf_{n\to\infty}\frac1n
                       \sum_{j=0}^n 2^j\rho_{2^j}=0.            \tag{3}
$$
特别地，$l\rho_l\to0$ 足够。[标准柱曲率给出的外幂界](volume.md#一个反演后的行列式)会给该谱隙。那里取每端至多二次的磁多项式，行列式各项只用四点以内的共形律，便得二腿空间有界能带有限维。

**实际缺口。** [平移响应的上界](quadratic.md#矩阵下界和表示向量的上界)直接给 $\rho_l\lesssim l^{1/2}$。单点的正交性只给 $\sum_l\epsilon_l^2<\infty$，因为每个相邻二幂的投影增量被计至多五次。这里没有证明 (1)–(3) 中任何一项。

## 一个分离的非零响应

选两个非负非零光滑窗 $f,g$，在第一坐标上严格分离，支在两个不交小球内。取光滑紧支无散速度 $v$，在两窗邻域分别等于 $e_1,0$。例如把 $e_1\times(x-x_0)/2$ 乘以靠第一窗为一、避开第二窗的光滑截断后取旋度。令 $F=\Psi(f)\cdot\Psi(g)$。

对 $R=2^k$，按 $O(3)$ 的 Haar 概率选 $O$，按 $[0,1)^3$ 的均匀概率选 $b$，取
$$
    x_i=O(i+b)/R,\qquad u_i=O^t v(x_i),\qquad
    Y_i=R^{-\Delta}\Psi\big(R^3\kappa(R O^t(\cdot-x_i))\big).
$$
这些读数的二、四点和单位格完全相同，故所有投影用同一套系数。将 $\Xi,\Pi$ 理解为在本表中的实现。写
$$
    \Xi_l(u)=l^{-3}\sum_{z\in\mathbb Z^3}
                 \Pi_{z+D_l}\Xi\big(\chi((\cdot-z)/l)u\big).
$$
取足够大的固定二幂 $C_*$，$L=C_* R$。则
$$
   \lim_{R\to\infty} R\int E[\Xi_L(u) F]\,dO\,db
      =2\iint f(x)g(y)(v(x)-v(y))\cdot\nabla|x-y|^{-q}\,dx\,dy
      \ne0 .                                                     \tag{4}
$$
梯度对 $x$ 取。先把 $F$ 换成
$$
        F_R=R^{q-6}\sum_{i,j} f(x_i)g(x_j)Y_i\cdot Y_j .
$$
由 $\kappa$ 的七次再现和 Taylor 余项，单窗误差在固定紧集上一致为 $O(R^{-8})$，故由四点配对上盖 $\|F_R-F\|_2=O(R^{-8})$。在 $L=C_* R$，用平移响应的梯度上界逐项求和得 $\|\Xi_L(u)\|_2=O(\sqrt R)$，因有效中心数为 $O(L^3)$，每项速度一阶差为 $O(R^{-1})$。选 $C_*$ 使每个有效中心的 $z+D_L$ 都含两窗全部格点，即可在与 $F_R$ 的配对中删去投影。求和恢复 $\Xi(u)$。由 (1) 所用的响应式及
$$
     dG(i-j)=R^{-q-1}O^t\nabla |x_i-x_j|^{-q}+O(R^{-q-2})
$$
在两窗间一致成立，Riemann 和给出 (4)。

## 层间差

分解 $\Xi_L=\Xi_1+\sum_{l<L}(\Xi_{2l}-\Xi_l)$。用 $\chi$ 的细分式，将大盒中心改为 $z-lw$，得到
$$
  \Xi_{2l}(u)-\Xi_l(u)= l^{-3}\sum_{z,w}\frac{a_w}{8}
         (\Pi_{z+D_{2l}-lw}-\Pi_{z+D_l})
                 \Xi\big(\chi((\cdot-z)/l)u\big).               \tag{5}
$$
以下以 $I_l(R)$ 表 (4) 左侧取一层差的值，底层 $\Xi_1$ 单独同样处理，把投影差换成 $\Pi_{D_1}$，代价 $\rho_1$ 换成固定常数。

先看 $cR\le l<L$，其中 $c>0$ 稍后固定。对 $v$ 用 Fourier 反演，每个非零项在 (5) 中除去权的范数至多 $C_v(1+l/R)\rho_l$。有效 $z$ 有 $O_c(l^3)$ 个，故
$$
                          |I_l(R)|\lesssim_c l\rho_l .          \tag{6}
$$
这样的层仅有固定多个。选有限终层避免了在 $l\gg R$ 求和的要求。

以下说明对所有 $l<cR$ 也有 (6)，且若 $B=0$，每固定层在 $R\to\infty$ 时趋零。有上述谱隙时，$B=0$ 还使 (6) 多出 $(l/R)^\delta$，某个 $\delta>0$。由此若有 (2)，在 $B=0$ 下逐层支配收敛与 (4) 矛盾。若用 (3)，对 $R=2^k$ 的左侧取绝对值再按 $k\le n-\log_2 C_*$ 作算术平均。每个 $j$ 的总权由几何级数一致控制，底层贡献 $O(1/n)$，沿 (3) 中的子列同样与 (4) 矛盾。

## 去掉各向同性的部分

固定 $w$，将 $A_{l,w}(e_a\mathbf1_{\{i\}})$ 写成 $\sum_{j,k}A^{i,a}_{jk} Z_{jk}$，系数关于 $j,k$ 对称。$i\in Q_{2l}$，$j,k\in Q_{10l}$。设
$$
\begin{split}
 K(x,D)&=E[(\Psi(x+D/2)\cdot\Psi(x-D/2)-2|D|^{-q})F],\\
 h&=(j+\alpha+k+\beta)/2,\qquad d=j+\alpha-k-\beta ,
\end{split}
$$
其中 $\alpha,\beta$ 分别按 $\kappa$ 积分。配对核按分离磁核及其局部可积延拓理解。将 (5) 中对 $b$ 的积分和对 $z$ 的和换成 $R^3\,dX$，$X=O(z+b)/R$，再取 $x=X+Oh/R$。于是除去 $a_w/8$，本项为
$$
 R^{4-q}l^{-3} \sum_{a,i,j,k} A^{i,a}_{jk}
     \int (Oe_a)\cdot v(x+O(i-h)/R)\,
                 K(x,Od/R)\,dO\,dx\,\kappa(\alpha)\kappa(\beta)\,d\alpha\,d\beta .
                                                               \tag{7}
$$
每层是有限表，换序可由 Wick 上盖直接作。先在速度中减去 $v(x)$，其积分因 $O\mapsto -O$ 和 $K$ 关于 $D$ 为偶而为零。取 $c$ 足够小，使速度差仅在一个与两窗都有固定正间距的紧集上非零，两磁点也与两窗分离。再将 $K$ 换成减去 $D$ 方向平均的 $K^\circ$。确实对固定 $t$ 有
$$
             \int (Oe_a)\cdot v(x+Ot)\,dO=0 .
$$
当 $t\ne0$，给定 $Ot$ 后 $Oe_a$ 的均值沿 $Ot$，故此式由零散度和球面积分得出。$t=0$ 时由对称性立即成立。

在上述紧集及 $|D|\lesssim l/R$，有
$$
           |\partial_D^\gamma K^\circ(x,D)|
                       \lesssim |D|^{3-q-|\gamma|},\qquad |\gamma|\le2 .   \tag{8}
$$
若 $B=0$ 则为小 $o$。若再有正谱隙，可在幂次上加某个 $\delta\in(0,q-1)$。对原场，由[二腿能量三投影](diagonal.md#不用紧谱的分离极限)知，球内的反足磁对去方向平均后能量至少三，能量三部分在 $B=0$ 时为零。放在固定分离小球内与两窗配对，径向因子为 $|D|^{D_{\rm rad}-q}$，其中 $D_{\rm rad}$ 表径向能量。方向导数在固定半径处对光滑点向量取，径向对数导数的能量幂由固定缓冲吸收，再用谱定理即可。外窗向量范数一致有界，可取支撑极小的两窗并以分离球的反演定义外词。Wick 部分在 $D=0$ 附近光滑偶对称，去方向平均后从二次起，因 $q>1$ 也有上述界。

## 用二点控制系数配对

置 $p=3-q\in(1,2)$。在 (7) 中保留上节固定紧集的 $x$ 积分，对速度作 Fourier 反演。频率 $\eta$ 给出的差为
$$
 e^{\mathrm i\eta\cdot O(i-h)/R}-1
    =(e^{\mathrm i\eta\cdot Oi/R}-1)e^{-\mathrm i\eta\cdot Oh/R}
                  +(e^{-\mathrm i\eta\cdot Oh/R}-1).             \tag{9}
$$
第一项对 $i$ 合并后得到对称系数表 $T_{jk}$，满足
$$
            \|\textstyle\sum T_{jk} Z_{jk}\|_2
                \lesssim (l/R)|\eta|(1+|\eta|)\rho_l .
$$
这是对指数差积分一次，将 $i_b/l$ 乘上在 $[-2,2]^3$ 为一的光滑紧支截断，用其一次加权可积的 Fourier 变换和 $\rho_l$ 的定义。第二项对 $i$ 合并后范数至多 $\rho_l$。

其余 $j,k$ 的矩阵写成
$$
  M_{jk}=\gamma(j/l)\gamma(k/l)
        \iint \kappa(\alpha)\kappa(\beta)\,m(h)
                         K^\circ(x,Od/R)\,d\alpha\,d\beta ,
$$
其中 $\gamma$ 在 $[-10,10]^3$ 为一、支在 $[-11,11]^3$，光滑，$m$ 分别为 (9) 右侧的后一个因子和第二项。若需要再减小 $c$。写 $H=1$ 或 $H=l/R$ 分别对应这两种 $m$，则 $m$ 至二阶的 $l$ 倍尺度导数均由 $C H(1+|\eta|)^3$ 控制。对 $a,b\in\{0,1\}$，有
$$
       \|\nabla_j^a\nabla_k^b M\|_{\ell^2}
             \lesssim H(1+|\eta|)^3\,l^{3-a-b}(l/R)^p .          \tag{10}
$$
这里用各坐标单位差分。确实 (8) 及乘积法则给每项绝对值至多
$$
 C H(1+|\eta|)^3 l^{-a-b}(l/R)^p
        \left(\frac{1+|j-k|}{l}\right)^{\min(0,p-a-b)} .
$$
对角附近的负幂用有界紧支窗卷积控制，差分可沿单位线段积分导数。最坏幂 $p-2>-1$ 在三维局部平方可积，求和得 (10)。在 $B=0$ 时保留 (8) 的固定层小 $o$，有隙时保留额外 $(l/R)^\delta$。

由[副本下界 (4)](quadratic.md#矩阵下界和表示向量的上界)，对任一对称表 $T$ 有
$$
 \left|\sum T_{jk}M_{jk}\right|
 \lesssim \|\textstyle\sum T_{jk}Z_{jk}\|_2
            \big\|\,|s|^{p/2}|t|^{p/2}\widehat M(s,t)\big\|_2 .
$$
末项由 (10) 在两变量各作一次 Hölder 插值，至多 $C H(1+|\eta|)^3 l^{3-p}(l/R)^p$。代回 (7)，用 $\widehat v$ 的快速衰减积分，所得尺度因子恰为
$$
             R^{4-q}l^{-3}(l/R)l^{3-p}(l/R)^p=l .
$$
故 (6) 及其两项改进均成立，证毕。
