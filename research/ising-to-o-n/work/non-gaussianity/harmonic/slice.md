# 端点表后逐点固定极点尺度的实场

**研究推导，待复核。** 取[全端点表](catalog.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点和周期热力学极限、W、可积二荷纪录及共同子列。已读 $k$ 个实轴的全部竖边端点，记为 $A$，未读 $n=N-k$ 根轴记为 $B$。仍用该文的 $I,\mathsf P_k,s_I,H,W,Z_k,Z_N,R_s,L_0,D,I_j^*$。本页 $y\in\mathbb R^n$ 为确定参数，可随格距在任一固定紧集变化，不能由端点表选取。

## 结论

对 $\beta\ge0$ 固定，令
$$
       E_R(I,y)=\int\left|F_{I,\beta}(y,w)-
                          (1+\beta)^{-n/2}R_{s_I}(y)L_0(w)\right|^2
                                                        d\gamma(w).
$$
若 $k\ge2$，有
$$
              \boxed{\qquad\mathbb E_{\mathsf P_k} E_R(I,y)
                                             \longrightarrow0 .\qquad}
                                                                    \tag{1}
$$
若 $k=1$，则有固定正偶数 $p$ 使
$$
          \boxed{\qquad
             \mathbb E_{\mathsf P_1}
                  \tau^p(n_1)_p E_R(I,y)\longrightarrow0 .
                   \qquad}                                          \tag{2}
$$
$(j)_p=j(j-1)\cdots(j-p+1)$。因此 $k=1$ 时限制 $s_I\ge\delta$ 后仍有一次均值趋零，$\delta>0$ 任意固定。不加限制有 $E_R(I,y)\to0$ 依表概率，因为 $s_I$ 的极限没有零原子。这里的结论都是对所选确定参数一致，不将上确界放到 $\mathsf P_k$ 的期望内。

## 一个全耦合图上的矩界

只在 $k=1$ 时需要这一步。取
$\mathbb Q_N=Z_N^{-1}e^W\,d\mathbb P^{\otimes2}$，其中 $W=\langle Y,Y'\rangle$。以 $\overline M=(M+M')/2,\ \Delta=M-M'$。有固定 $c>0$ 对每个固定 $1\le j<\infty$ 给出
$$
       \|\tau H-|\eta\overline M^A|^2\|_{L^j(\mathbb Q_N)}
                                  \lesssim_j\tau^c .                 \tag{3}
$$

写 $U=\eta Y,\ U'=\eta Y'$，$V=\tau W$。取相对胞径 $\tau^\theta$ 的正磁胞投影 $F$，$\theta>0$ 充分小，例如还要求 $\theta<1/100$，记 $D_F=I-F$。由[空轴的极点阶矩 (1)](axis.md#参考律的高阶矩)，独立初图下每一轴的
$$
                T_a=\langle D_F U^a,D_F (U')^a\rangle
$$
在 $A_*/\tau$ 阶均值下为 $O_{A_*}(\tau^{c_0})$，$c_0>0$，$A_*$ 可取任意固定大数。按[换测度的分档](fixed.md#无场方向的高模)用于 $|T_a|^j$，即得
$$
                 \|T_a\|_{L^j(\mathbb Q_N)}
                                 \lesssim_j\tau^{c_0}
$$
因为 $|V|$ 有一致小指数矩且 $Z_N\ge1$，将 $A_*$ 取为依赖 $j$ 的充分大常数即可。$\eta M,\eta M'$ 也有一致的小平方指数矩，均见[末端界 (9)](turn.md#一个有小超额的水平)。

低模将[熵下界的有限网](fixed.md#低模的熵)改在例外事件上作一次。用 $\mathbf U=(U,U')$，设
$$
            L=\|F\mathbf U\|,\quad
            G=\|FP\mathbf U\|^2,\qquad
            P=I-vv^{\mathsf T}.
$$
取 $0<a<\min(c_0,1/4)$。从 $L$ 的任意固定 $j$ 阶范数为 $O_j(\tau^{-3\theta/2})$ 及各 $T_b$ 的矩界可知
$$
           L>\tau^{-1/16}\quad\text{或}\quad
                         \sum_b |T_b|>c_1\tau^a
$$
的 $\mathbb Q_N$ 概率小于 $\tau$ 的任意固定正幂，$c_1>0$ 充分小且固定。这里 $L$ 的界将[末端的单窗界](turn.md#空轴控制其余方向)用于各胞的归一列即可，最后用高阶 Markov。

在其余样本中若 $G>\tau^a$，则
$$
       V\le L^2/2+c_1\tau^a
         \le \max_{b\in\mathcal N}\left\{
             \langle b,\mathbf U\rangle
               -\tfrac12(\|b\|^2-\gamma\|P b\|^2/N)\right\}
                                - c_1\tau^a .
$$
$\gamma>0$ 为单层谱隙下界，$\mathcal N$ 取 $F$ 的像中半径 $C\tau^{-1/16}$ 球的 $\tau$ 网。事实上不取网时最大值是 $L^2/2+g G/2$，其中 $1+g=(1-\gamma/N)^{-1}$，取网损失 $O(\tau^2)$。
代入 $e^{V/\tau}$ 并回原图积分，按所引有限网的单层有号磁窗上界，所得概率至多
$$
          \exp\{(-c_1\tau^a+C\tau^{3/4-6\theta})/\tau+
                                    C\tau^{-3\theta}\log(1/\tau)\}.
$$
因而 $G$ 的任一固定阶范数为 $O_j(\tau^a)$，用 $L$ 的更高矩处理所丢事件。这控制了 $\tau H$ 的全部余模，主模差只需再扣 $\tau|\Delta^A|^2/4$，其范数由[差模式 (8)](../duplicate/approach.md#同一场的竖边展开)为 $O_j(\tau)$。得到 (3)。

## 全维的径向上界

对 $z=(u,y)\in\mathbb R^k\oplus\mathbb R^n$ 写
$$
   \begin{aligned}
     F_R^*(z)&=\mathbb E
          e^{W+|\Delta|^2/4-|\overline M-z/\eta|^2},\\
     G_R(z)&=\mathbb E
          e^{W+(1-\beta)|\Delta^B|^2/4-|\overline M-z/\eta|^2}.
   \end{aligned}
$$
前者径向，按[实磁参数的小球 (1)–(2)](radial.md#实磁参数的小球)，
$$
       F_R^*(z)\to D^N\mathcal L(z)^2
                   \text{ 于 }L^1(dz),\qquad
       \int_{|z|\le r} F_R^*(z)\,dz\lesssim r^N\qquad(r\ge\eta).
                                                                    \tag{4}
$$
有 $0\le G_R\le F_R^*$。令 $b_*=2^{-k/2}(1+\beta)^{-n/2}$。则
$$
       \int_0^\infty r^{N-1}\!
              \sup_{|z|=r}|G_R(z)-b_*D^N\mathcal L(z)^2|\,dr\to0.
                                                                    \tag{5}
$$
从任一子列再取子列，使 (4) 在几乎每个半径成立。固定这种半径，用两层都加实场 $z/\eta$ 的独立律改写 $F_R^*$。除去 $l_R(z/\eta)^2$ 后，权就是两层的余模内积指数，$G_R$ 额外乘
$$
                   e^{-|\Delta^A|^2/4-\beta|\Delta^B|^2/4}.
$$
(4) 的逐点收敛和[带场重叠极限](../largefield/pressure.md#初始强场的重叠)给余模指数的一致可积性。$\Delta$ 在独立实场律下有协方差 $2I$ 的高斯极限，独立于余模，故额外因子给 $b_*$。对任意变动的方向，先把实场转到固定轴，再抽收敛的旋转子列，故对整个球面一致。以 (4) 支配即得 (5)。

还可以在 (5) 中给径向测度多乘任意固定的非负整数次幂 $r^j$。确实 $F_R^*$ 的高阶径向矩等于常数乘 $\eta^N Z_N$ 以及
$$
          \mathbb E_{\mathbb Q_N} e^{|\Delta|^2/4}
                                     |\eta\overline M+\eta Z|^j
$$
其中 $Z$ 是独立协方差 $I/2$ 的高斯。差模式平方指数权可取略高于一次的矩，主模式有小平方指数矩，所以可去掉无穷远。$|z|\le\eta$ 上 $F_R^*$ 也有一致上界，由[实二次权 (2)](../onset/sobolev.md#主模加实二次)。

## 固定 $y$ 时的范数

当 $k\ge2$ 取 $p=0$，当 $k=1$ 取充分大的固定正偶数 $p$。记 $N_A=\sum_{a\le k} n_a,\ L_p(I)=\tau^p(N_A)_p$，$L_0(I)=1$，此处 $L_p(I)$ 与余报告 $L_0(w)$ 以变量区分。按端点表展开，插入 $L_p(I)$ 是把 $e^H$ 乘 $(\tau H)^p$。因此
$$
 \begin{aligned}
    &\mathbb E_{\mathsf P_k}
                L_p(I)\int F_{I,\beta}(y,w)^2\,d\gamma(w)\\
    &\quad=\frac1{\pi^{k/2}\eta^k Z_k}
       \int_{\mathbb R^k}
          \mathbb E\left[(\tau H)^p
             e^{W+(1-\beta)|\Delta^B|^2/4-|\overline M-(u,y)/\eta|^2}
                \right]du .
 \end{aligned}                                                    \tag{6}
$$
这是对缺少的 $A$ 轴实参数补一次高斯积分。$k=1$ 时可在右端将 $(\tau H)^p$ 换成 $|u|^{2p}$，误差趋零。具体地，对任意 $\delta>0$，
$$
            |a^p-b^p|\le\delta |b|^p+C_{p,\delta}|a-b|^p .
$$
取 $a=\tau H,\ b=|u|^2$。在第二项去掉 $B$ 轴的高斯定位因子，$u$ 的积分则使 $u=\eta(\overline M^A+Z^A)$，$Z^A$ 如上。由 (3) 及差模式的 Hölder 余量，此项的总费用至多
$$
              C_{p,\delta} \frac{Z_N}{Z_k}\tau^{cp}
                     \lesssim_{p,\delta}\eta^{-n}\tau^{cp}.
$$
必要时将 (3) 的 $c$ 缩小至 $1/2$ 以下。选 $cp>n/2$。第一项只需下面 $|u|^{2p}$ 积分的有界性，最后让 $\delta\downarrow0$。

对 $u$ 作极坐标积分，写 $r=\sqrt{|u|^2+|y|^2}$。此时径向测度除去球面常数为
$$
                    r(r^2-|y|^2)^{p+k/2-1}\mathbf1_{r>|y|}\,dr .
$$
关键是 $p+k/2-1\ge0$。故 $r$ 远离零时，可由 (5) 及其带幂版本在积分里替换 $G_R$，误差对 $y$ 一致趋零。$r\le\delta$ 时此权至多 $r^{k+2p-1}\,dr$，由 (4) 的小球估计及 $r<\eta$ 的界分档合计，费用至多 $O(\delta^{k+2p})$。于是若 $y\to y_*$，(6) 的极限为
$$
       \frac{D^n}{(1+\beta)^n I_k^*}
                 \int_{\mathbb R^k}|u|^{2p}\mathcal L((u,y_*))^2\,du .
                                                                    \tag{7}
$$
这里归一因子用[部分轴压强 (2)](catalog.md#归一常数与平方)。

## 匹配内积

目标函数在相同 $L_p(I)$ 权下的平方积分也趋于 (7)。$s_I$ 弱收敛由[条数的 Laplace 变换](catalog.md#归一常数与平方)。其小指数矩一致有界，说明如下。
将每条已读竖边的系数从一改成 $e^{c\tau}$，在[逐点奇异值界 (1)](seam.md#全部奇异值)中取两层、$k$ 个零衰减和 $n$ 个完全衰减，分子至多 $C\eta^{-k}$，与 $Z_k$ 同阶。因此 $L_p(I)$ 的加权弱极限就是乘 $|u|^{2p}$。

为得内积下界，用[单层实场测试 (4)–(5)](catalog.md#只倾斜一份的下界)，表上的测试再乘 $L_p(I)$，相应右侧的原始积分只多 $(\tau q H)^p,\ q=e^{-\lambda\tau}$。$p$ 为偶数，仍可用 Fatou。两层独立强场联合极限中该因子趋于 $|u|^{2p}$，不影响其它因子。随后用[剖面比 (6)](catalog.md#剖面比的完全单调性)，用 $y_*$ 构造 Laplace 混合，得到内积下极限至少为 (7)。将测试中的 $R_{s_I}(y_*)$ 换成 $R_{s_I}(y)$，用 $s_I$ 的紧性和矩界、$R_s\le1$ 以及 (6) 的有界性即知不影响答案。最终目标范数、实际范数及内积三项相抵，得到 (1)–(2)。
