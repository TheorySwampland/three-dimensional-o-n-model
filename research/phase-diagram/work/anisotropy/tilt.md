# 斜轴记录和全温区的纵向响应

**研究推导，待复核。** 固定三维最近邻单位球面铁磁，任意有限 $N\ge3$。第一轴 $X$ 为外场方向，$Y,W$ 为两根横轴。逆温度在给定的正紧区间 $J$。$M_\beta(h)$ 为正场体磁化，$M_\beta(0)=m_\beta=m_*(\beta)$。下文将记录轴斜放在纵轴和横轴之间，这样共同转动后的一阶项能读出纵向涨落。斜轴在有序点的条件均值读法另见[可见块平均](../thermal/predict.md)，本页使用真实正场的有限周期图和稀疏记录。

## 记号

在偶周期图 $\Lambda$，$V=|\Lambda|$，原律为 $\mu$，$0<h\le1$。记
$$
   T=(X-Y)/\sqrt2,\qquad U=(X+Y)/\sqrt2,\qquad g=h/\sqrt2 .
$$
故场为 $gT+gU$。写
$$
   M=\mu X_0,\quad A=1-N\mu Y_0^2,\quad
   \bar m=\mu T_i=M/\sqrt2,\quad
   \bar A=\mu(T_i^2-W_i^2)=A/2,\quad c=\bar A/\bar m.
$$
有 $M^4\le A\le M^2$，因而 $M^3/\sqrt2\le c\le M/\sqrt2$。我们考察
$$
                        F=\sum_i(U_i^2/2-c U_i).
$$
独立抽样集 $S$ 的密度为 $p\in[h,1/2]$。令 $t=g/p$，$a=g\mathbf1+t\mathbf1_S$。记录 $S$ 及 $R_i=U_i+\xi_i$，$\xi_i$ 独立标准实高斯。给定记录的读数写作尖括号。记
$$
 \begin{gathered}
    K_{ij}=\langle W_iW_j\rangle,\qquad
    m_i=\langle T_i\rangle=g\sum_j K_{ij},\qquad
    A_i=\langle T_i^2-W_i^2\rangle,\qquad b_i=(K a)_i,\\
    H_{ij}=\langle Z_i W_i W_j Z_a\rangle,\qquad
    B_{ij}=\langle Z_i W_j Z_a W_a\rangle,\qquad
    C_i=g\sum_j H_{ij},\qquad D_i=C_i-c b_i .
 \end{gathered}
$$
$Z$ 是[一对额外标签](virtual.md#条件图和一对标签)，$H,B$ 对应原文的 $H^a,M^a$。给定全部平面外坐标，真实 $U$ 场和 $U$ 记录不涉及隐平面 $T,W$。故原来的标记路比较、正性、(2)、(4) 均保持，特别
$$
  m_i^4\le A_i\le m_i^2,\quad
  H_{ij}\le2 b_i K_{ij},\quad
  B_{ij}\ge\tfrac12 m_i^3 m_j,\quad
  0\le C_i\le 2 b_i m_i .                                            \tag{1}
$$
$C_i$ 中的两条场列可以互换，故 $C_i=\sum_j a_j H_{ij}^{g\mathbf1}$。

## 记录边缘同时保留一阶和二阶控制

固定 $S$，记录密度为 $\rho(R)$。对紧支光滑 $\psi$，$w_i=\partial_{R_i}\psi$，未测点取零。定义
$$
        \mathcal L\psi=-\rho^{-1}\sum_{i\in S}\partial_{R_i}(\rho b_i w_i).
$$
有两个估计
$$
 \boxed{\qquad
  \mathbb E(\mathcal L\psi)^2\ge
      \mathbb E\sum_{i,j\in S} B_{ij}(\partial_jw_i)^2,\qquad
  \mathbb E(\mathcal L\psi)^2\ge
      c_0 t\,\mathbb E\sum_{i\in S}b_iw_i^2.
       \qquad}                                                       \tag{2}
$$
第一式用[带噪的二阶分部](virtual.md#加入独立高斯噪声)。原分部里的向量 $g_i(w)$ 加上 $g w_i$，即旋转真实 $U$ 场的项。平方公式中对显式坐标求导的费用不变。转动记录试验在二阶多出 $-g\sum w_i^2 U_i$，与 $W_a^2-Z_a^2$ 的乘积期望为零，因而仍给第一式。

第二式先回到完整的真实 $U$ 表作为记录，记此时 $b_i$ 为 $\widehat b_i$。用[完整表平方恒等式 (6)](virtual.md#两次分部)，其右端各项非负，特别保留 $\sum a_i\widehat b_i w_i^2$。由分部及像稠密性得
$$
       \operatorname{Var}\Phi(U)\le
                    \mathbb E\sum_i\frac{\widehat b_i}{a_i}
                                           (\partial_i\Phi)^2 .
$$
这里 $a_i\ge g$，完整表边缘关于投影先验的密度光滑严格正，$\widehat b_i/(1-U_i^2)$ 同样如此，故球面提升仍适用。对 $R_S$ 的测试先估计其给定 $U$ 的均值，用此式及 Jensen。关于独立噪声的条件方差用一维估计
$$
      \operatorname{Var}\varphi(\xi)\le
                 C\,\mathbb E\frac{|\varphi'(\xi)|^2}{1+\xi^2}
$$
逐坐标张量化。确实在 $x>0$ 写 $\varphi(x)-\varphi(0)$ 为积分，用权 $e^{-r^2/4}/(1+r^2)$ 作 Cauchy。倒数权在 $[0,x]$ 的积分至多 $C(1+x)e^{x^2/4}$，再对 $x$ 积分，$x<0$ 同理。因为 $|U_i|\le1$，最终可换成 $C/(1+R_i^2)$ 的权。

对 $i\in S$ 有
$b_i/a_i\ge K_{ii}\ge c_1/(1+R_i^2)$。给定其它自旋后，该点相对于单点球面乘 $e^{R_i U_i}$ 仅有有界指数改动。若 $|R_i|\ge2$，保留与其同号且 $1-|U_i|$ 在 $[1/(2|R_i|),1/|R_i|]$ 的部分，按球面坐标密度直接积分，此部分概率有统一正下界，条件 $W_i^2$ 均值至少 $c_2/|R_i|$。故
$$
      \operatorname{Var}\psi(R_S)\le
                       C t^{-1}\mathbb E\sum_{i\in S} b_i w_i^2 .
$$
右边的加权和等于 $\mathbb E[\psi\,\mathcal L\psi]$，用 Cauchy 就给 (2) 第二式。

## 斜角的一阶项

记 $F_S^\#=\sum_{i\in S}(R_i^2/2-cR_i)$。在 $U,W$ 平面共同转动，$U\mapsto U+\delta W$，$W\mapsto W-\delta U$ 在一阶成立。真实场给出导数 $g\sum_j W_j$。与[平方读数的分部](virtual.md#加入独立高斯噪声)合用，有
$$
 \mathbb E[F_S^\#\mathcal L\psi]
   =\mathbb E\sum_{i,j\in S}(H_{ij}+\mathbf1_{\{i=j\}}b_i)
                               \partial_j w_i
                       +\mathbb E\sum_{i\in S}D_iw_i .               \tag{3}
$$
$C_i$ 中的求和遍历全图。确实对 $Z_i Z_a W_i w_i$ 作共同转动，转动以后乘场导数的项保留所有 $j$。噪声部分照常作高斯分部。

右边末项不能直接按 $D_i$ 的二阶矩估计，因为 $i$ 已被测量。以下用负号上标表示只撤回点 $i$ 的记录，保留 $a$ 不动，特别 $a_i=g+t$。给定其它记录，$D_i^-$ 是 $D_i$ 的条件平均。则
$$
 \begin{aligned}
  |\mathbb E[D_i w_i\mid R_{S\setminus i}]|
   \le {}& C\frac{|D_i^-|}{\sqrt{b_i^-}}\,
                \big(\mathbb E[b_i w_i^2\mid R_{S\setminus i}]\big)^{1/2}\\
     &+C\frac{b_i^-}{\sqrt{B_{ii}^-}}\,
          \big(\mathbb E[B_{ii}(\partial_i w_i)^2\mid R_{S\setminus i}]
                 \big)^{1/2}.
 \end{aligned}                                                       \tag{4}
$$
证明时把 $R_i=x$ 的条件密度记为 $\rho_i$。它与标准高斯密度之比、$b_i/b_i^-$ 及 $B_{ii}/B_{ii}^-$ 均夹在 $e^{\pm C(1+|x|)}$ 之间，后两项用给定全表时的非负性。第一项用 $D_i^-\mathbb E[w_i\mid R_{S\setminus i}]$ 及 Cauchy。对余项用
$|D_i-D_i^-|\le C b_i^- e^{C|x|}$，来自 (1)，并在 $w_i$ 中减去 $w_i(0)$。一维基本定理及 Cauchy 以 $B_{ii}\rho_i$ 为权，余下要积的因子至多为
$$
       \int e^{C|x|}
         \left(\int_{-|x|}^{|x|}e^{z^2/2+C(1+|z|)}\,dz\right)^{1/2}
                              \rho_i(x)\,dx\le C' .
$$
这给出 (4)。因而局部记录本身带来的偏差只需用与对角项相同的二阶导数费用。

在 (3)、(4) 中用 (2) 和像稠密性，再按 $p^{-1}$ 加权用方差凸性。给定真实自旋后 $\mathbb E_\xi F_S^\#$ 与相应的无噪声和只差常数。用上标 $\circ$ 表示在未强制抽样的记录上将 $a$ 换为 $g\mathbf1+t\mathbf1_{S\cup\{i,j\}}$，若下标只有 $i$ 就只强制 $i$。记
$$
        L_i^\circ=\frac{(H_{ii}^\circ+b_i^\circ)^2}{B_{ii}^\circ}.
$$
由[两点强制的计算 (4)](modulus.md#强制加入两点)，有
$$
 \begin{aligned}
   \frac{M h}V\operatorname{Var}_\mu F
      \le C\,\frac M V\mathbb E\left[
       t\sum_{i\notin S} L_i^\circ
         +h\!\!\sum_{\substack{i,j\notin S\\i\ne j}}
                          \frac{(H_{ij}^\circ)^2}{B_{ij}^\circ}
         +\sum_{i\notin S}\frac{(D_i^\circ)^2}{b_i^\circ}\right].
 \end{aligned}                                                       \tag{5}
$$
最后一项的系数用 $h/(tp)=\sqrt2$。此项在应用抽样恒等式以前已通过 (4) 撤去第 $i$ 个记录，所以保留了两项之差。其它项允许用局部指数权的常数比较。

## 后验偏差与方差

记 $\ell=\log(2/h)$，暂要求 $t\ell\le M$，体积极限中的误差对 $h$ 的每个正紧区间及给定温区一致消失。取 $E_i=\{|m_i-\bar m|>\bar m/2\}$，$P_0=p M^{-6}\ell^2$。使用[条件均值和带权平方和](posterior.md)，有
$$
 \begin{aligned}
    \mathbb E(m_i-\bar m)^2&\le C p^{1/3}+o_V(1),\\
    \mathbb E[(m_i^2+M^2)\mathbf1_{E_i}]&\le C M^2 P_0+o_V(1),\\
    \frac hV\mathbb E\sum_{j\colon m_j\le 2M}\sum_i K_{ij}^2
                       &\le C M p^{1/3}+o_V(1).
 \end{aligned}                                                       \tag{6}
$$
第一式按块边长 $p^{-1/3}$ 把块均值方差及块差平方相加，第二、三式见[任意点组的 (10)、(11)](projection.md#记录的熵估计)。这里记录轴和场成固定斜角，只需说明信息量和常数列。给定全表 $T$ 或 $W$ 或整张自旋表，带噪记录对标准高斯的相对熵平均至多 $pV/2$，由平移高斯和凸性。非零频高斯支配对任何方向成立。$T$ 的常数列方差由 $X,Y$ 反射及纵横比较至多 $M/(hV)$，$W$ 的行和在条件下仍按 $m_i/g$ 读取。因此没有损失。

(5) 前两项通过[横向投影 (8)–(12)](projection.md#以整组为单位抽样)中单点组的估计，含外面的 $M/V$ 在内至多为
$$
        C\left[\frac tM+p^{1/3}+\frac{M^3 P_0}t+h^4\right]+o_V(1).
                                                                    \tag{7}
$$
具体地，正常端点上分母至少 $c M^4$，分子用 (1) 和 $b_i^\circ\le C(m_i+t\ell)+\epsilon_i$，其中 $\mathbb E\epsilon_i^2\le C h^{20}$，见[抽样上尾](modulus.md#两个抽样上尾)。对角项只用 $K_{ii}\le1$，其它项用 (6) 末行。异常项用 $B_{ij}^\circ\ge t H_{ij}^\circ$ 及 $H_{ii}^\circ\ge c_1 b_i^\circ$，对正常或异常的另一点用 $g\sum_j K_{ij}=m_i$，再用 (6) 第二行。

记 $V_A=\mathbb E[(A_i-\bar A)^2]$。对 (5) 末项，
$$
     M\,\mathbb E\!\left[\mathbf1_{\{i\notin S\}}
                      \frac{(D_i^\circ)^2}{b_i^\circ}\right]
       \le C\,[V_A+M^2p^{1/3}+tM+M^4P_0+h^4]+o_V(1).              \tag{8}
$$
为证此，先固定平面外全部坐标，再按独立 $S$ 取均值。$b_i^\circ$ 中未强制的部分回到 $2m_i$，$C_i^\circ$ 中相应部分回到 $2A_i$。具体地，令帽号表示条件角图，把
$$
       t\sum_j(\mathbf1_{\{j\in S\}}-p)
                     (\widehat K_{ij},\widehat H_{ij}^{g\mathbf1})
$$
的二阶矩按 $S$ 计算，再平均全部坐标。因 $\widehat H_{ij}^{g\mathbf1}\le 2\widehat K_{ij}$ 且 $g\sum_j\mathbb E\widehat K_{ij}=\bar m$，结果至多 $C t M$。强制 $i$ 还多 $C t^2\le C t M$。给定 $S,R_S$ 用条件 Jensen，得到
$$
      \mathbb E[(b_i^\circ-2m_i)^2+(C_i^\circ-2A_i)^2]\le C t M .
$$
由 $\bar A=c\bar m$，在 $E_i^c$ 用 $b_i^\circ\ge m_i\ge \bar m/2$ 和 (6) 即可。在 $E_i$ 用 $|D_i^\circ|\le C M b_i^\circ$ 及上述 $b_i^\circ$ 的抽样上尾，用 (6) 第二行即为 (8)。

## 二次梯度与纵向方差

由[单点二次读数的梯度 (1)](../center/dilate.md#结论)，$T_i^2-W_i^2$ 的零和加权和满足与线性坐标相同形式的高斯支配。因此
$$
                   V_A\le C p^{1/3}+o_V(1).                         \tag{9}
$$
确实按[后验均值的频率分割](../center/dilate.md#后验均值)作同一论证，记录的每点信息量仍至多 $p/2$。只需核对原读数的常数列。展开
$$
         T^2-W^2=(X^2+Y^2)/2-W^2-XY .
$$
$X^2$ 写成一减去所有横向平方之和，每个横向平方全图和的方差至多 $C V/h$，用[正场投影方差 (1)](../../../ising-to-o-n/work/center-kernel/projection.md#一模型和结论)即可。$XY$ 在原场下均值为零，给定绝对值后符号比较给
$0\le\mu(X_iY_i X_jY_j)\le\mu(Y_iY_j)$。故常数列只付 $C/(hV)$，得 (9)。

现在设 $M\ge h^{1/20}$，取
$$
                  p=(h/M)^{3/4},\qquad t=g/p .
$$
对充分小的 $h$，$p\in[h,1/2]$ 且 $t\ell\le M$。有
$$
     \frac{M^3P_0}t\le C h^{1/2}M^{-9/2}\ell^2
                           \le C(h/M)^{1/4}.
$$
最后一步因为 $h^{1/4}M^{-17/4}\ell^2\le h^{3/80}\ell^2$。于是 (5)–(9) 给
$$
             \frac{M h}V\operatorname{Var}_\mu F
                       \le C(h/M)^{1/4}+o_V(1).                    \tag{10}
$$
对每根横轴 $Y'$，把记录轴改为 $U=Y'$，隐平面选 $X$ 和另一根横轴，$g$ 换成 $h$，记录轴没有场。测试取 $\sum_i (Y_i')^2/2$，(3) 没有末项。按完全相同的 (7) 费用和 $p$，所有这些测试也满足 (10)。这里只使用 $N\ge3$。

将 $F$ 在真实 $Y$ 反射下取偶部。反射保持原律，故方差不增，且所余为
$$
           \sum_i\left[\frac{X_i^2+Y_i^2}4-\frac{A}{2M}X_i\right].
$$
把第一项用球面恒等式化成常数与横向平方之和。由方差平方根三角及 (10)，得到
$$
       \boxed{\quad
       \frac{A^2}M\, h \partial_h M\le C(h/M)^{1/4}+o_V(1)
                          \qquad(M\ge h^{1/20}).
       \quad}                                                        \tag{11}
$$
这里 $\partial_h M=V^{-1}\operatorname{Var}\sum_i X_i$。因 $A\ge M^4$，乘回 $M^{1/4}$ 后有
$$
      h M^{29/4}\partial_h M\le C h^{1/4}+o_V(1).
$$
若 $M<h^{1/20}$，则 $h\partial_h M\le M$，左边至多 $h^{33/80}$。从而最后一式在整个温区及小场区间成立。其余正场可用有界性和 $h\partial_h M\le M$。

## 全温区的两个连续模

上述结论给出
$$
 \boxed{\begin{aligned}
     0\le M_\beta(h)^{33/4}-m_\beta^{33/4}
                                   &\le C h^{1/4},\\
     |m_{\beta'}^{37/8}-m_\beta^{37/8}|
                                   &\le C|\beta'-\beta|^{37/224},\\
     0\le M_\beta(h)-m_\beta&\le C h^{1/33},\\
     |m_{\beta'}-m_\beta|&\le C|\beta'-\beta|^{1/28}.
 \end{aligned}}                                                      \tag{12}
$$
第一式在固定正场紧区间先于周期图积分，送体积无穷，再送下端场趋零。特别得
$M_\beta(h)^{37/8}-m_\beta^{37/8}\le C h^{37/264}$。在周期图用[全温区键能方差 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)得
$$
       |\partial_\beta M|\le C h^{-1/3}\sqrt{\partial_h M},
       \qquad
       |\partial_\beta M^{37/8}|
                       \le C h^{-17/24}+o_V(1).
$$
在固定正场积分再送体积无穷。比较两温度的撤场极限时，取 $\delta=|\beta'-\beta|\le1$，$h=\delta^{33/28}$，两次撤场及中间变温的三项均至多 $C\delta^{37/224}$。这证明第二式。最后两式由相应的凹幂得到。

这里控制了有序分支及其端点的变化速率，尚未控制变化方向。特别地，(12) 并未排除开区间上的磁化率发散和零磁化并存。
