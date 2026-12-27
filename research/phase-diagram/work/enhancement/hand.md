# 四分量的左右旋转与两份角流

研究推导，待复核。任意有限图，四分量普通指数边，零场。取两张正交平面，以 $r_i\in[0,1]$ 记第一张的半径平方。给定整表，独立取两张圆周图上的角流 $p,q$，即[平面流](../../../ising-to-o-n/work/dimer-hit/angle-current.md)的有向 Fourier 次数。记
$$
        M=E(pp^{\mathsf T}\mid r),\qquad
        L=E(qq^{\mathsf T}\mid r),\quad F=M+L,\quad D=M-L .
$$
按全表概率，不带荷的 $M$ 关于 $r$ 逐坐标按半正定序不减，$L$ 不增，且 $ED=0$。用 $X=p+q,Y=p-q$ 定义实对称阵上的双线性形式
$$
               H(T,S)=\operatorname{Cov}(X^{\mathsf T}TX,
                                                Y^{\mathsf T}SY).
$$

## 两条热边的精确读法

令 $E_e$ 为边 $e$ 的单坐标投影，$Z(s)$ 为图中每条普通边另串时间 $s_e$ 的球面热核后的配分，热生成元 $\Delta$。则包括 $e=f$ 在内，
$$
            \boxed{\qquad
               \partial_{s_e}\partial_{s_f}\log Z(0)=9H(E_e,E_f).
                     \qquad}                                         \tag{1}
$$
事实上把自旋写为单位四元数 $z+w\mathbf j$。左乘 $e^{\mathbf i u}$ 在两平面都加角 $u$，右乘 $e^{\mathbf i v}$ 在第一平面加 $v$、第二平面减 $v$。因此各边分别作左、右扭转后的配分除以原配分是 $(X,Y)$ 的联合特征函数。原图允许所有自旋同时作任意共同左乘与右乘，故左、右的虚单位可以彼此独立地取为任一单位虚四元数。特别将左微分平方沿 $\mathbf i,\mathbf j,\mathbf k$ 求和，右侧亦然。两种求和各为球面 Laplace，因为各自的三条速度是切向正交单位基且轨道是大圆。左右作用交换，即使在同一条边上也可先后使用。两个二阶算子相乘，在配分上便给出九倍的混合四阶矩，除以配分再扣除两个二阶读数的乘积即得 (1)。

## 径向协方差以外的部分

给定 $r$，以 $\kappa_p$ 记 $p$ 的四阶累积张量在两张实对称阵上的缩并，$\kappa_q$ 同理。则
$$
 \begin{aligned}
       H(T,S)
       ={}&\operatorname{Cov}(\operatorname{tr}(TF),\operatorname{tr}(SF))\\
         &+E[\kappa_p(T,S)+\kappa_q(T,S)]
                             +2E\operatorname{tr}(TDSD).             \tag{2}
 \end{aligned}
$$
将 $X,Y$ 代入，条件于表用 $p,q$ 独立对称即可。特别有两条结论。

* 对任意实向量 $v,w$，有
$$
 H(vv^{\mathsf T},ww^{\mathsf T})
       \ge\operatorname{Cov}(v^{\mathsf T}Fv,w^{\mathsf T}Fw)
                                      +2E(v^{\mathsf T}Dw)^2.        \tag{3}
$$
* $H$ 是全体实对称阵上的半正定形式。

前一条因为两个条件四阶累积张量的这种读数都是非负，见[平面流的四阶比较](../../../ising-to-o-n/work/dimer-hit/angle-current.md#条件于振幅的两份流)。同一比较还给 $\kappa_p(T,T),\kappa_q(T,T)\ge0$。为证后一条，余下只须说明 $E\operatorname{tr}(TDTD)\ge0$，其中 $T$ 可不定号。$D$ 随 $r$ 按半正定序不减，且均值零。沿任意次序依次揭示各点的 $r_i$，把 $D$ 展成鞅差。各步条件均值对本步揭示值仍按半正定序不减，由表格条件和条件 FKG 得出。交叉步平均为零，同一步用两份独立揭示值作差，所得 $D$ 的条件均值差半正定或半负定，故给非负迹。具体是[振幅下的鞅差](../../../ising-to-o-n/work/dimer-hit/angle-current.md#恢复振幅)论证，此处用在两张表的差上。

## 单点不产生径向和的协方差

对任一点 $i$，整张矩阵有
$$
                         E[F\mid r_i]=E F .                           \tag{4}
$$
实际上只作共同虚单位的左扭转，各边扭角可任意。则右乘仍是完整的连续对称群，且在该点方向上可迁，故固定该点的扭转配分与方向无关。用任意实列 $v$ 给各边左扭角 $t v_e$，在零处求二阶导数，便得 $E[(v\cdot X)^2\mid r_i]=E[(v\cdot X)^2]$。条件于整表，左边二次量的均值正是 $v^{\mathsf T}Fv$，证得 (4)。

(1)–(3) 在[两平面交叉项](../../../ising-to-o-n/work/dimer-hit/angle-current.md#完整旋转和的缺项)中把全部可能的负项集中到两个条件二阶矩之和的表协方差。这个和在 $r\leftrightarrow1-r$ 下是偶函数，且 (4) 排除了单点投影。本页没有给出不同边之间该项的符号。若能在 (1) 的不同边上证明右侧非负，也可把每条既有热边用普通链近似，保留求导处的小段。按[热图的混合导数判据](../../../ising-to-o-n/work/dimer-hit/metric.md#等价定理)即可回到任意两点积。

## 单点对差矩阵的完整投影

还有下述精确式。记 $\overline F=E F$，$z_i=2r_i-1$，则存在满足
$$
      0\preceq K_i\preceq\overline F,\qquad
      E[D\mid r_i]=z_i K_i,\qquad
      (K_i)_{ef}=\overline F_{ef}\quad(e\ni i\ \text{或 } f\ni i)       \tag{5}
$$
的实对称阵 $K_i$。给定 $s_i=1$，将左扭转和右扭转的虚单位分别换为任意纯虚方向 $\xi,\zeta$，对两扭角各求一次导数。取负号且按原配分归一的读数关于 $\xi,\zeta$ 双线性。因钉住图仍可共同共轭，读数必为 $\xi\cdot\zeta$ 乘一份与两方向无关的边矩阵。给定 $s_i=u$ 时共同右乘 $\bar u$，左方向不变，右方向换成 $u\zeta\bar u$。在两方向都取 $\mathbf i$ 时，标量变为
$\mathbf i\cdot(u\mathbf i\bar u)=z_i$。
另一方面这一混合微分在给定 $r$ 后读 $E[XY^{\mathsf T}\mid r]=D$。于是有 (5) 的条件公式。$D$ 逐坐标不减，条件格序给 $K_i\succeq0$。在 $r_i=1$ 时 $E[L\mid r_i]=(\overline F-K_i)/2$，且第二张平面的所有接触 $i$ 的边都没有流，这证明其余断言。这里在端点取条件读数可用普通有限图的连续性。

令
$$
         T_{ij}=\left\langle\frac{4 C_{ij}^2-1}{3}\right\rangle ,
                  \qquad h_i=v^{\mathsf T}K_i w.
$$
有 $E z_i z_j=T_{ij}/3$，可先给定两点的内积，以 $z_j$ 是二次带状分量且 $E z_i^2=1/3$ 得到。因有限指数图与独立球面等价，$T$ 严格正定。对 $v^{\mathsf T}Dw$ 作整组 $z_i$ 的线性投影，(5) 给 $E[z_i v^{\mathsf T}Dw]=h_i/3$，于是
$$
      E(v^{\mathsf T}Dw)^2\ge \frac13 h^{\mathsf T} T^{-1} h .
$$
特别对两边 $e,f$，只在它们的端点并集 $I$ 上投影，(3) 给
$$
  H(E_e,E_f)\ \ge\
   \operatorname{Cov}(F_{ee},F_{ff})
                  +\frac23\overline F_{ef}^{\,2}
                                  \mathbf1^{\mathsf T}T_{I,I}^{-1}\mathbf1 .
                                                                    \tag{6}
$$
与 (4) 合看，差矩阵有明确的单点角荷二分量，和矩阵在此空间上完全正交。
