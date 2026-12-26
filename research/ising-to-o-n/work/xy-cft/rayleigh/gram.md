# 真实高斯磁报告的 Hermite 内积是两列强 Rayleigh 次数

**有限表定理，研究推导待复核。** 对零场自由铁磁 XY，取非负实磁窗，每窗读两色及独立标准高斯。下文把真实报告的多项式外微分连同内积写成一个非负整数表上的逐位前移。两列次数中，反转第二列的号，再按[有向场端取补](../operator/cover.md#负号场端改读空位)处理负号，即有强 Rayleigh 逼近。无需给真自旋施加外场。取补在展开的**次数**上进行，实际磁报告仍按原律取值。

## 两列次数的生成函数

在有限图取 $z_x=e^{\mathrm i\theta_x}$，选有限个实非负窗 $b_{ix}$。写
$$
  S_i=\sum_x b_{ix}(\cos\theta_x,\sin\theta_x),\qquad
  Y_i=S_i+G_i,\qquad
  y_{i,\pm}=(y_i^1\pm\mathrm i y_i^2)/\sqrt2 ,
$$
$G_i$ 为独立标准二维高斯，与真场独立。记 $a=(i,\sigma)$，$\bar a=(i,-\sigma)$，$\sigma_a=\pm1$。各窗允许重叠，也可用零窗。定义多项式
$$
 H_\alpha(y)=[t^\alpha]\exp\left(\sum_a t_a y_a-
                                              \sum_i t_{i,+}t_{i,-}\right),
       \qquad \alpha\in\mathbb N^{2m},
$$
其中 $m$ 为窗数，$\mathbb N$ 含零。系数中已含阶乘分母。对称实矩阵
$K_{\alpha\beta}=E[H_\alpha(Y)\overline{H_\beta(Y)}]$ 满足
$$
 \boxed{\quad
  \sum_{\alpha,\beta}K_{\alpha\beta}t^\alpha u^\beta
   = \exp\Big(\sum_a t_a u_a\Big)
       E\exp\Big(\sum_a (t_a S_a+u_a S_{\bar a})\Big)
   =:\mathcal K(t,u) .
 \quad}                                                            \tag{1}
$$
给定真场作高斯积分，两边各自的内部配对恰被消去，留下相同下标的跨列配对。将右侧磁源作 Fourier 展开，每项都是非负实系数乘一枚整数荷矩，后者由铁磁边展开非负。两列互换相当于反射第二色，故矩阵实对称。它在任意有限下标上严格正定，因为报告具有处处正的密度，各 $H_\alpha$ 的最高次项线性无关。若 $K_{\alpha\beta}>0$，则
$$
                       \sum_a\sigma_a\alpha_a=\sum_a\sigma_a\beta_a .
$$
两列总次数可以不同。

任取 $r_a>0$，$r_{i,+}=r_{i,-}=r_i$，令
$$
  \Pr(A=\alpha,B=\beta)
     =K_{\alpha\beta}r^{\alpha+\beta}/Z,\qquad Z=\mathcal K(r,r).
$$
它有两块独立的来源。

* 在确定正纵场 $h_x=2\sqrt2\sum_i r_i b_{ix}$ 的[有向场端](../operator/cloud.md#格点上的精确过程)中，每个位置的端按窗及列分组。每列的第 $i$ 窗剂量为 $\sqrt2 r_i b_{ix}$。第一列按原号，第二列反号计数，分别得 $A^0,B^0$。
* 另取相互独立的 $D_a\sim\mathrm{Poisson}(r_a^2)$，两列各加同一份，$A=A^0+D,\ B=B^0+D$。

这由 (1) 给出，$D$ 正是**两列共享**的高斯配对次数。真报告没有按 $h$ 改权。$h$ 是把全部次数的矩阵元归一成一张概率表时引入的辅助量。

## 单端耦合和正算子

对 $A$ 的负号和 $B$ 的正号取补。在有限逼近中，第一块是[齐次实稳定表](../operator/cover.md#负号场端改读空位)。第二块将 $\exp(r_a^2 t_a u_a)$ 用 $(1+r_a^2 t_a u_a/N)^N$ 逼近，取补后每一因子为两个变量的非负线性组合。乘积、合并同类变量、再极化给出同一张齐次强 Rayleigh 表。真实次数的各固定指数矩随逼近收敛。取原格自由极限或 W 下的固定连续非负光滑窗极限也一样，因为磁窗有固定阶 Wick 界，生成函数在各紧集局部一致收敛。

给出任意部分次数，在剩余的一类中指定相邻两个值，若两条件均有正概率，则可耦合其余次数恰改一枚，方向由总净荷守恒确定。确实对已定的各类次数给出具体的极化代表，两份相邻条件的代表只差一位。按极化的类内对称性，这不改变剩余各类的条件分布。[负关联的单端耦合](../operator/cover.md#负号场端改读空位)给出结论，最后按两个边缘的紧性取耦合极限。特别地，给 $A=\alpha$ 与 $A=\alpha+\mathbf e_a$ 时，$B$ 的两份样本恰差一次以下改动之一。

* 在某个 $\sigma_b=\sigma_a$ 的坐标增加一枚。
* 在某个 $\sigma_b=-\sigma_a$ 的坐标减少一枚。

令 $\pi$ 为任一列的边缘，$T f(\alpha)=E[f(B)\mid A=\alpha]$，在 $\pi$ 的支撑上取值。$T$ 是 $\ell^2(\pi)$ 上的自伴 Markov 收缩，且 $0\preceq T\preceq I$。非负性来自 (1) 的 Gram 性。记
$$
 \|f\|_K^2=E[f(A)\overline{f(B)}]=\langle f,T f\rangle_\pi,\qquad
 \Psi_f(y)=Z^{-1/2}\sum_\alpha f(\alpha)r^\alpha H_\alpha(y).
$$
先只取有限支撑 $f$，则有
$$
 \boxed{\quad
     \|T f\|_{\ell^2(\pi)}^2\le \|f\|_K^2
          =E|\Psi_f(Y)|^2\le\|f\|_{\ell^2(\pi)}^2 .
 \quad}                                                             \tag{2}
$$
因此 $\Psi$ 可连续延至 $\ell^2(\pi)$。设 $g_a$ 是在次数 $a$ 增加一枚时 $f$ 的改动上界。沿用[逐位预测 (3)–(4)](../operator/cover.md#逐位预测)，得
$$
 \begin{aligned}
      \operatorname{Var}_\pi(Tf)&\le
                      \|f\|_K^2-|E_\pi f|^2\\
             &\le\sum_{a,b} g_a g_b\,\sigma_a\sigma_b
                                       \operatorname{Cov}(A_a,B_b).
 \end{aligned}                                                       \tag{3}
$$
最后一个和的每一项都非负。第一行用 $T^2\preceq T$ 作用在减均值后的函数上。实函数的第二行直接用两列的非负权有号和各自加减 $f$ 后作负关联，第二列的有号和要反号。

复函数同样不损常数。取两张独立的 $(A,B)$，用[交替路的共同表示](../operator/exchange.md#两份余表的共同表示)，两份 $D$ 中的每枚 Poisson 对也视为连接两列的一条路。确实给出两份总数，每对归哪一份是独立公平号。对给定无色路表，把第一份的 $f(A),f(B)$ 展成路号的 Walsh 系数 $u_S,v_S$。由另一份等于翻转全部号，
$$
    \|f\|_K^2-|E_\pi f|^2
             =2 E\sum_{|S|\ {\rm 奇}} u_S\overline{v_S}.
$$
有贡献的 $S$ 中每条路都必须连接两列。对每条跨列路 $\gamma$，端类为 $a,b$，由翻此号的平方差有
$\sum_{S\ni\gamma}|u_S|^2\le g_a^2/4$，相应的 $v$ 项至多 $g_b^2/4$。将每个非空 $S$ 至少计一次，对每条路作 Cauchy，右侧至多为 $E\sum_\gamma g_a g_b/2$，只计跨列路。由[路数恒等式 (2)](../operator/exchange.md#真实核就是交换次数)，即为 (3) 末行。

## 外微分与普通导数的正分解

用 $dy_a$ 作复化外积的正交基。各坐标的导数是实偏导数在这一基中的分量，$\partial_a y_b=\delta_{ab}$。由生成式，
$$
  \partial_a H_\alpha=H_{\alpha-\mathbf e_a},\qquad
       \partial_a\Psi_f=\Psi_{R_a f},\qquad
       R_a f(\alpha)= r_a f(\alpha+\mathbf e_a),
$$
负次数取零。对交错 $j$ 次表 $f=(f_I)$ 按分量求和定义 (2) 的范数。令
$$
     \mathfrak d f=\sum_a dy_a\wedge R_a f .
$$
则 $\Psi$ 与外微分严格交换，且每个次数的 $\Psi$ 都保范。特别地，全部次数至多 $d$ 的多项式三形式到四形式的最小非零奇异值平方，恰等于
$$
     \inf_{\substack{\operatorname{supp}f\subset\{|\alpha|\le d\}\\
                                        \mathfrak d f\ne0}}
           \frac{\|\mathfrak d f\|_K^2}
                {\operatorname{dist}_K(f,\ker\mathfrak d)^2} .          \tag{4}
$$
这里的核也限在同一有限次数空间。用复数不改变实矩阵的最小非零奇异值。该核恰为次数至多 $d+1$ 的二形式的微分，逐个实齐次次数用径向收缩同伦即得。

以 $x^{\underline p}=x(x-1)\cdots(x-p+1)$ 记下降阶乘。对任意多重指标 $\nu$，有
$$
 \boxed{\quad
    E|\partial^\nu\Psi_f(Y)|^2
      = E\left[f(A)\overline{f(B)}
                         \prod_a D_a^{\underline{\nu_a}}\right].
 \quad}                                                             \tag{5}
$$
直接对 $D$ 作 Poisson 移位，两列各同时增加 $\nu$，系数为 $r^{2\nu}$。尤其以 $D_*=\sum_a D_a$，把所有有序 $k$ 次导数平方相加，右侧乘子为 $D_*^{\underline k}$。更细地，**固定每一份 $D$ 后**仍有
$$
        E[f(A)\overline{f(B)}\mid D]\ge0 .
$$
因为第一块的系数矩阵是单项式 $S^\alpha/\alpha!$ 在真场下的 Gram 矩阵，两列同时平移固定次数仍半正定。故 (5) 可以用任意非负的 $D$ 函数加权，仍得非负二次型。对每一份 $D$，各单项 $f(A)\overline{f(B)}$ 本身无需非负。

(2)–(5) 把真实报告的二次型交给同一张非负表。要给 (4) 下界，仍须控制 $\langle f,Tf\rangle_\pi$ 中的抵消。只在 $\ell^2(\pi)$ 中控制一个原函数的范数，或只证 $T$ 保持单枚改动界，均未给出 (4) 的多项式下界。
