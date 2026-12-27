# 反向角的谱隙与两窗全部磁根的分层估计

**研究推导，待复核。** 加强[两窗第一零点](aperture.md#结论)。两增量的分块行列式给每一个实角次数一个对称矩阵，其在反向位置的最小奇异值有定量下界。把两窗相对单位和角的场强都选到所读根的量级，可以在一个谱带内对所有根一起计费。

## 结论

取[两窗第一零点](aperture.md#结论)的任意零场有限铁磁球面图、整数 $N\ge2$、非负窗 $f,w$ 及 $L,V_f,M,D_f,R_f,R_w$。设
$$
     E=\sqrt{D_f}R_w/L^3,\quad m=M/L^2,\qquad
     \Psi(u)=Z(uf/L,w),\qquad
     \gamma_1\ge\gamma_2\ge\cdots\ge0
$$
为 $\Psi$ 的根模倒数，按重数，不足补零。$\sum\gamma_i\le1$，$\sum\gamma_i^2=m$。则对 $0<b\le1$，
$$
 \boxed{\qquad
      \sum_{b\le\gamma_i\le2b}\gamma_i^2
                     \le C b^{-2}\sqrt E\,m^{1/4}.
       \qquad}                                                       \tag{1}
$$
特别
$$
 \boxed{\qquad
          m\le C E^{2/11},\qquad
          \gamma_1^4\le C\sqrt E\,m^{1/4},
              \qquad\gamma_1\le C E^{3/22}.
       \qquad}                                                       \tag{2}
$$
常数为绝对常数。两窗可交换，固定支撑时可取局部极限。由[无碰撞概率](../duplicate/interpolate.md#同一对窗的无碰撞概率)，任意整数 $j\ge2$ 的同号 $j$ 荷相对亏损至多 $C\binom j2 E^{2/11}$。所以[宽纪录的两尺度平均 (2)](../axispair/scale.md#不用-w-的平均界)左端可直接用 $C j^2 E_{r,s}^{2/11}$ 上控，最大倒根的平均则可用 $C E_{r,s}^{3/22}$，两处均按凹性求平均。

从 (1) 到 (2)，$\gamma_i<m/2$ 的平方和至多 $m/2$。在 $\gamma_i\ge m/2$ 的各二进带上求和，有 $m\lesssim\sqrt E\,m^{1/4}m^{-2}$。这给首式。再取 $b=\gamma_1$ 即可。$m=0$ 时结论显然。若 $E\ge m^{3/2}$，则 $\sqrt E\,m^{1/4}\ge m$，故以下只考虑 $0<E<m^{3/2}$，零参数时由[第一零点的证明](aperture.md#平衡及一侧的根)已知 $m=0$。

## 正角曲率始终至多两倍交叉强度

先以任意单位使 $L=1$。记
$$
          P(u,v)=Z(w+u f,w+v f)/Z(w,w).
$$
对于任意 $t>0$，令 $D_t(\vartheta)$ 为[实角代价](aperture.md#实角代价的一阶界)，场腿为 $2w,2t f$。则
$$
       D_t''(0)\le 2t,\qquad
          D_t'(\vartheta)\le C t\quad(\pi/2\le\vartheta\le\pi).
                                                                    \tag{3}
$$
第二式只用所引文的 (2)。第一式在[行列式逼近 (5)](aperture.md#在两个正实点读出矩阵代价)上计算。固定一个逼近，省略其下标，矩阵仍用 $B,C,A$ 表示。对角相似变换给
$$
  P(t e^x,t e^{-x})=\det R(x),\qquad
       R(x)=\begin{pmatrix}I+t e^x B&-t A\\
                               t A^\top&I+t e^{-x} C\end{pmatrix}.
$$
$B,C\succeq0$，$R=R(0)$ 的对称部分至少为一，故 $\|R^{-1}\|\le1$。置 $J=\operatorname{diag}(I,-I)$，$D=t\operatorname{diag}(B,C)$，$JR$ 实对称。因此
$$
   \partial_x^2\log\det R(x)\big|_{0}
       =\operatorname{tr}(R^{-1}D)-
             \operatorname{tr}\!\left[(D^{1/2}R^{-1}J D^{1/2})^2\right]
                 \le t\operatorname{tr}(B+C).
$$
第二项是实对称平方。两份迹各是单边增量的一次对数导数，按[同号的一阶上界](../spur/field.md#一侧荷源)过极限各至多 $L=1$。令 $x=\mathrm i\vartheta$ 便得 (3)。

## 给每一根交叉行的预算

对每个逼近按正的 $t$ 设
$$
   B_t=(I+t B)^{-1},\quad C_t=(I+t C)^{-1},\qquad
      Y_t=t B_t^{1/2} A C_t^{1/2}.
$$
有以下谱隙。对任意固定有限图以及 $t$ 的任意给定正紧区间，所有充分靠后的逼近在该区间满足
$$
 \boxed{\quad
    H_t=\begin{pmatrix}(I-tB)B_t&Y_t\\
                  Y_t^\top&-(I-tC)C_t\end{pmatrix},
             \qquad s_{\min}(H_t)\ge \frac{c}{1+t}.
         \quad}                                                     \tag{4}
$$
$c>0$ 是绝对常数，所需逼近精度可以依赖图和区间。

确实对复变量 $z$ 考察 Laurent 多项式 $P(tz,t/z)$。在 $z=-e^x$ 时，其零点就是下列矩阵的奇异点，
$$
    H_t(x)=\begin{pmatrix}
     (e^{-x/2}I-t e^{x/2}B)B_t&Y_t\\
      Y_t^\top& (t e^{-x/2} C-e^{x/2}I) C_t
                  \end{pmatrix}.
$$
从 $R$ 的两对角块中代入 $z,1/z$，把第二行块变号，非对角元的公共符号按需用对角相似变换调整，再对角合同即得。作为 $z$ 的非零根只有负实根。事实上在作半指数缩放前，两对角块可写成 $I+t zB$ 和 $-I-t C/z$，非对角块互为转置。当 $\Im z\ne0$ 时，虚部在这两对角块上同号，所以任何零向量必落在 $\ker B\oplus\ker C$，但在这部分的压缩仍可逆，因将第二行块变号后对称部分为单位阵。$z>0$ 时同样由对称部分排除。对实 $|x|\le1$，
$$
                  H_t'(x)\preceq -\tfrac12 e^{-1/2} I .
$$
这里用了 $0\preceq B_t,C_t\preceq I$ 及 $tB B_t=I-B_t$ 等恒等式。

设某个根为 $z=-e^x$。在实角 $\vartheta$ 处，每份根对 $-\partial_\vartheta\log|P(t e^{\mathrm i\vartheta},t e^{-\mathrm i\vartheta})|$ 的贡献恰为
$$
                  \frac{\sin\vartheta}{2(\cosh x+\cos\vartheta)} .
$$
所有贡献在 $(0,\pi)$ 同号，Laurent 单项式无贡献。对 $t$ 在所取紧区间，实际实角配分一致有正底，因此逼近的该导数一致趋于 $D_t'(\vartheta)$。取 $d=c_1/(1+t)$，$\vartheta=\pi-d$。若有 $|x|\le d$，单份贡献至少 $c_2/d$，选充分小的绝对 $c_1$ 就和 (3) 矛盾。由上述 $H_t'(x)$ 的界及极小极大式，$H_t(0)$ 的任何特征值距零小于 $d e^{-1/2}/2$ 都会在 $[-d,d]$ 内产生一枚这样的根。这给 (4)。

特别地，设 $B$ 的某个单位特征向量为 $e_i$，特征值为 $b_i>0$。在 $t_i=1/b_i$ 处，(4) 的左上块在 $e_i$ 上为零。因此
$$
                   \|Y_{t_i}^\top e_i\|^2\gtrsim(1+t_i)^{-2}.
                                                                    \tag{5}
$$
对任何 $t\asymp t_i$，左边把 $t_i$ 改为 $t$ 后仍同阶，直接在两边的特征基上比较即可。

## 在所读尺度调整两窗的单位

固定 $0<b\le1$，令 $t=1/b$。不改 $\Psi,E,m$，使 $L=1$ 且 $\sqrt{D_f}= b\sqrt E\,m^{-1/4}$。由[逐对的半正定性](../summable/average.md#两对变量的正性)及 $E<m^{3/2}$，
$$
 \begin{aligned}
       R_w&=b^{-1}\sqrt E\,m^{1/4},&
       R_f&\le\sqrt{D_f m}=b\sqrt E\,m^{1/4},\\
       |B(f,w;f,w)|&\le \sqrt{R_f R_w}\le\sqrt E\,m^{1/4},&
       D_f&\le b^2\sqrt E\,m^{1/4}.
 \end{aligned}
$$
置 $S=b^{-2}\sqrt E\,m^{1/4}$，可设 $S$ 小于固定小常数，否则 (1) 由 $m\le1$ 成立。按[正源乘积分解 (3)](../axispair/angle.md#正源上的乘积分解)在 $u=v=t$ 以及 $u=v=2t$ 应用上述四个界。再用 $0\le\log\Psi(u)-\log P(u,0)\le u R_w$，对这两点的充分靠后逼近得到
$$
          |\log\det(I+Y_u^\top Y_u)-u^2 V_f|\le C S
                            \qquad (u=t,2t).                       \tag{6}
$$
矩阵仍指此份逼近中的矩阵。没有近似 $V_f$ 本身的必要。

在 $B,C$ 各自的特征基上写
$$
           Y_{2t}=2D_1 Y_t D_2,\qquad
            (D_1)_{ii}^2=\frac{1+t b_i}{1+2t b_i},
            \quad (D_2)_{jj}^2=\frac{1+t c_j}{1+2t c_j}.
$$
两矩阵都是收缩，$c_j$ 是 $C$ 的特征值。置 $\alpha_j=s_j(Y_t)^2$，$\beta_j=s_j(D_1 Y_t D_2)^2\le\alpha_j$。由 (6)，
$$
    \sum_j\left[\log(1+\alpha_j)-\tfrac14\log(1+4\alpha_j)\right]
       +\tfrac14\sum_j\log\frac{1+4\alpha_j}{1+4\beta_j}\le C' S .
$$
两部分均非负。第一项的标量函数递增且在零附近可比于自变量平方，因此各个 $\alpha_j$ 都小。第二项遂给 $\sum_j(\alpha_j-\beta_j)\lesssim S$。在矩阵条目上计算这份平方和的差，得到
$$
        \sum_{i:\ b/2\le b_i\le 3b}\|Y_t^\top e_i\|^2
                  \lesssim S .
$$
确实 $t b_i\ge1/2$ 时 $1-(D_1)_{ii}^2\ge1/4$。在 $t_i\in[t/3,2t]$ 用 (5)，故
$$
                 b^2\,\#\{i:b/2\le b_i\le3b\}\lesssim S .          \tag{7}
$$

## 从有背景的一侧根换回原根

在每个逼近内令 $\gamma_i^{(n)}$ 是 $\Psi$ 的逼近根模倒数，和 $b_i$ 同样按递减次序。则
$$
              b_i\le\gamma_i^{(n)},\qquad
             \sum_i (\gamma_i^{(n)}-b_i)\le R_w+o(1).
$$
第一式可沿 $Z(v w+u f,w)$ 在 $v=0$ 到一之间逐根跟踪。对数沿 $v$ 的导数在 $u$ 平面所有留数非负，故实根向更负的方向移动。具体地，在重数固定的开区间内，根 $\lambda(v)$ 的留数为 $-m_\lambda\lambda'(v)$。除去恒重因子后只有有限个重数变化点，按序用连续性接合。零位时若有次数变化，则用倒根补零，非负的倒根不能从零增出。第二式读两份一次导数之差，正是[单边比较 (4)](aperture.md#平衡及一侧的根)在零处的一次项上界。

对 $b\le\gamma_i\le2b$ 的有限批指标，逼近的倒根最终在 $[3b/4,3b]$ 内。若 $b_i\ge b/2$，其平方和代价由 (7) 控制。其余每枚有 $\gamma_i^{(n)}-b_i\ge b/4$，平方和至多 $C b(R_w+o(1))$。取极限，$b R_w\le S$，即得 (1)。
