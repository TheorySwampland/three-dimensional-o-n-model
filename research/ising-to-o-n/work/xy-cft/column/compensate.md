# 只用同一正场段的两端读出零场几何导数

**原格推导，待复核。** 三维临界自由 XY，用[同一正场段的子盒](vacuum.md)及[任意阶核](overlap.md)。读数在趋于任一共形磁场的格距列上消失。不假定原格已收敛到这样的场。与相邻格距作差相比，下面直接控制当前格距的**伸缩、转动和特殊共形**微分，以便用于[真实高斯表](../aperture/casimir.md)。分母用正场的两份补偿量构造，不预先放入高斯表得分。

## 微分和整块读数

取实格长 $S\ge1$，磁单位 $\hat a(S)$ 用[固定正窗的第一色标准差](../aperture/score.md#窗与得分)，
$$
              \omega_S=-\partial_{\log S}\log\hat a(S),\qquad
              \hat a(S)\asymp a_{\lfloor S\rfloor},\qquad
                    |\omega_S|\le C .
$$
取向量场 $v$ 为三条平移、三条转动、伸缩 $v(x)=x$ 或三个
$K_a(x)=2x_a x-|x|^2 e_a$ 之一。写
$$
            q_v=\operatorname{div}v/3,\qquad
       L_v f=-v\cdot\nabla f-(3-\omega_S)q_v f.
$$
每个复磁窗带一号，按
$$
         Z_S^\sigma(f)=\frac{1}{S^3\hat a(S)}
                              \sum_{j\in\mathbb Z^3} f(j/S) z_j^\sigma
$$
测量。固定 $k$ 个窗，记 $F=\prod_{\nu=1}^k Z_S^{\sigma_\nu}(f_\nu)$，$F^{(v)}$ 为将其中一窗换成 $L_v f_\nu$ 后按 $\nu$ 求和。伸缩方向有 $F^{(v)}=\partial_{\log S}F$。特殊共形方向按[逐窗密度微分](../aperture/casimir.md#每根的表达式)，没有移动真格点。

取 $d=1,2,3$，令 $Q$ 为一座放在 $[-C_0 L,C_0 L]^3$ 内的长方体，$d$ 个边长至多 $C_0 L$，其余至多 $C_0$，$L\ge1$，允许各个方向。记 $V=L^d$。以下 $\|\cdot\|_{\otimes,Q}$ 为在 $H^4_0(Q)$ 的 $k$ 份 **Hilbert 张量积** 上的对偶范数，亦可把所有复号或实分量以平方和合并。将测试作零延拓。存在下述实际包络 $\epsilon(S)$ 使
$$
     \boxed{\qquad
        \|E_0 F^{(v)}\|_{\otimes,Q}
         \le C^k L^3 V^{k/2}(1+k/V)^{\beta_0 k/3}\,\epsilon(S),
                \qquad  \beta_0<3/4.
     \qquad}                                                       \tag{1}
$$
常数可依赖 $C_0$，不依赖 $S,k,L$。缩放的中心或 $K_a$ 的原点可置于半径 $C_0 L$ 内任一点，至多另付 $C(1+L)^2$，因为它们可由上述有限个场线性合成。

## 两强度补偿

只取正负数目平衡的 $k\ge2$ 枚，其余号表在真空的 $E_0 F^{(v)}$ 恒为零。真实正剂量 $h>0$ 时定义
$$
  B_S(h;v)= E_h F^{(v)}
      -(3-\omega_S)\sum_{y\in\mathbb Z^3}
                            q_v(y/S)\,h\operatorname{Cov}_h(F,X_y),
             \qquad X_y=\cos\theta_y .
$$
读者可用实标记计算第二项，插入只以实际 $h$ 列在同图求值。令 $b>1$ 固定，$c=3\log b$，$R=b^j S$，$j\ge0$ 整数。以 $h_R(u)$ 表[强度为 $e^u$ 的场强](mellin.md)。记录
$$
   B_S(h_S(0);v),\qquad
        J_{R,j}(v)=B_S(h_R(-c);v)-B_S(h_R(0);v).                  \tag{2}
$$
第一项在格长 $S$ 上读，第二项在 $R$ 上读尺度 $S/R=b^{-j}$ 的窗。两处均只用 $u\in\{-c,0\}$。

**固定层的消失。** 若格长 $R$ 的零场磁律趋于共形不动场 $P$，固定 $j$，则 $S$ 的极限相同，$\omega_S\to\Delta_P$。后者由标准差的二点积分直接微分，测试为 $-\operatorname{div}(x f)$，用极限的伸缩律。对 (2) 中每个正剂量分别有
$$
                        \|B_S(h;v)\|_{\otimes,Q}\to0              \tag{3}
$$
于固定 $k,L$，在规定的全部 $Q$ 上一致。下面先说明对光滑乘积测试的等式，范数传递见后。

极限端点过程的[特殊共形判据 (1)](../operator/special.md#一条判据)适用于每一正剂量。对相应的阶乘读数，移动项为 $\sum_\nu v\cdot\nabla_\nu$。总计数插入中重合枚给 $\sum_\nu q_v(x_\nu)$，系数 $3-\Delta_P$，其它部分恰为非重合的纵场微分。将恒等式乘负号、除去各阶乘标记的确定剂量，得到 $B_S$ 的极限为零。这使用 $q_{K_a}=2x_a$ 和 $3-\Delta_P=3/\chi$。平移及转动由不变性，伸缩由[同一恒等式的平移差](../operator/special.md#从一处活动度到任意小活动度)。测试支持可交叠，因只取阶乘项而重合位置的计数插入已单列。插入在有界区域内用[局部点表](../operator/cloud.md#局部全变差)及计数矩传递，物理位置和格胞代表之差由光滑性消去。尾项用下一节的带位移行和，在固定 $j$ 时对截断半径有指数小量。

## 两枚未配腿

写 $m=M(h)$，$h_R(-c)\le h\le h_R(0)$。有
$$
    \frac{m}{\hat a(S)}\le C b^{-\alpha j},\qquad
    \sum_y h(1+|y-u|/R)K_h(y,u)\le C m ,
                                  \qquad \alpha>1/2.               \tag{4}
$$
第一式用[全尺度幂](../operator/field.md#全尺度单位)，第二式用[横核指数尾](slope.md#频率和剂量的统一界)，保留 $|y-u|>A R$ 时右侧多付 $C e^{-c' A}$。对固定格点的 $k$ 枚标记积 $Z$，有[插入上盖 (2)](../operator/special.md#撤去剂量时的一阶空间矩)
$$
    0\le\operatorname{Cov}_h(Z,X_y)
                       \le\sum_\nu K_h(y,u_\nu) E_h Z_{\widehat\nu}.
$$
$Z_{\widehat\nu}$ 含奇数枚，故再用一次[实场抽取](../../large-charge/fieldpair.md#实场下的单腿抽取)的根分解，得到
$$
                E_h Z_{\widehat\nu}
                        \le m \sum_{\lambda\ne\nu}
                                      E_h Z_{\widehat\nu,\widehat\lambda}.
                                                                    \tag{5}
$$
这一式要从任一**接场**的腿分组。确实实色配对中各有向标记或接反号或接场。奇数保证至少一枚接场，对所有接场的可能腿求上界。对每一枚用该文删减路径的因子化，终点为场腿时费用恰为该点磁化，余图的荷矩不大于原图。只取任意预定的一枚当根不保证它接场。

令 $C_k(h;\boldsymbol x)$ 为格胞 $S^{-1}(u+[0,1)^3)$ 上的分片常值矩 $\hat a(S)^{-k}E_h Z$。将 $Q$ 各方向固定扩大两单位为 $Q'$。记
$$
              T_k(V)=V^{k/2}(1+k/V)^{\beta_0 k/3},\qquad T_0=1 .
$$
[重叠估计 (1)](overlap.md#结论)在 $Q'$ 上给 $\|C_k\|_2\le C^k T_k(V)$。证明原样使用边长 $r=\min(1,(V/k)^{1/3})$ 的小盒，所需数目至多 $C V r^{-3}$，只用 $Q'$ 的体积及最短边有固定下界。对 $q=1$ 或 $q=q_v$，(4)–(5) 给
$$
 \begin{aligned}
    &\left\|\sum_y h q(y/S)\hat a(S)^{-k}
                 \operatorname{Cov}_h(Z,X_y)\right\|_{L^2((Q')^k)}\\
    &\hspace{13mm}\le C^k (1+L+b^j)b^{-2\alpha j} T_k(V).
 \end{aligned}                                                       \tag{6}
$$
确实 $|q(y/S)|\le C(1+L+b^j|y-u_\nu|/R)$，被删两枚的积分至多付 $C V$，$V T_{k-2}\le T_k$。所有 $k$ 的多项式费用可并入 $C^k$。$q=1$ 时可删去 $1+L+b^j$。因此沿两端正场作 $d\log h$ 积分，得 $C_k(h_R(0))-C_k(h_R(-c))$ 的范数至多 $C^k b^{-2\alpha j}T_k(V)$，该段对数长度有共同上界。以上各步先在有限图作，标记固定时由正场尾界及普通导数传入全格。

## 取样算子与真实步长

把 $f$ 在 $u/S$ 的取值填入整个格胞，得从 $H^4_0(Q)$ 到 $L^2(Q')$ 的取样算子。它有共同范数上界。先作 $L_v$ 再取样时范数至多 $C(1+L)^2$。确实将空间分成单位小块，在稍大块上用局部 Sobolev 界控制至二阶的上确界，再对有界重叠的小块求和。对算子的各个张量因子取积，用上一节的 $L^2$ 矩上界，则
$$
 \begin{aligned}
      \|B_S(h_S(0);v)\|_{\otimes,Q}
          &\le C^k L^2 T_k(V),\\
      \|J_{R,j}(v)\|_{\otimes,Q}
          &\le C^k L^2 b^{-(2\alpha-1)j} T_k(V).                  \tag{7}
 \end{aligned}
$$
在第二行的运动部分使用 $C_k$ 两剂量之差，补偿部分直接用 (6)。$2\alpha>1$ 正是在此节省了特殊共形向量场所带的一次位移。

固定 $L,k$ 时，把全部区域先置入共同的较大开盒。取样算子以 $O_{L}(S^{-1})$ 的算子范数误差趋于不取样的嵌入或一阶微分；含 $\omega_S$ 的项另有 $\omega_S-\Delta_P$ 误差。极限嵌入从 $H^4_0$ 到 $L^2$ 经过至多一阶微分，是紧的。其有限次张量积仍紧，可用有限秩逼近。对偶作用在上一节一致有界的 $L^2$ 核族上，因而强紧。前节的光滑乘积测试给唯一极限零，这就证明 (3) 的范数版本，包含所有 $Q$。

令 $0<\theta<2\alpha-1$，在每个格长 $R$ 定义 $d(R)$ 为以下两类数的上确界。取 $L$ 为二进数、$k\ge2$、$d=1,2,3$、上列向量场、号表和所有允许的 $Q$。$\delta>0$ 为足够小的常数。
$$
       \frac{\delta^k}{L^3 T_k(V)}
                    \|B_R(h_R(0);v)\|_{\otimes,Q},\qquad
       \frac{\delta^k b^{\theta j}}{L^3 T_k(V)}
                    \|J_{R,j}(v)\|_{\otimes,Q},
              \quad j\ge0,\ R b^{-j}\ge1 .
$$
由 (7)、(3) 及统一的 $k,L,j$ 小尾，$d(R)$ 有界，且在格长趋于共形不动磁场时趋零。任取 $0<\delta'<\theta$，置
$$
                    \epsilon(S)=\sup_{j\ge0} b^{-\delta' j} d(b^j S).
                                                                    \tag{8}
$$
沿同一类格长亦趋零。可以直接使用任意较大的实际折扣包络。

最后 $B_S(h_S(0);v)+\sum_{j\ge0}J_{b^j S,j}(v)$ 望远镜相消，剩下零场 $E_0 F^{(v)}$。补偿项由 (6) 消失，固定 $S$ 的运动项用[真空积分](vacuum.md#指向真空的积分)传递。按 (8) 求几何级数即得 (1)，非二进 $L$ 只用扩大一档。若只需伸缩，可不使用特殊共形项，相应只需倍率轨道连续伸缩不动的极限。

这里的分母是两剂量的已补偿插入量，在实际格距可测，并不要求测量归一高斯密度的导数。还未从较弱的磁窗距离推得 (8) 中各项的同一上盖。
