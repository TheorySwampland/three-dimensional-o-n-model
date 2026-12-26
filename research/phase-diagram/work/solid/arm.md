# 两个端点的热响应及任意角时间子表的局部化

研究推导，待复核。三维最近邻零场 XY。假设 $\beta_\chi<\beta_c$，取开温带内几乎每个 $\beta$。采用[普通单源的整表密度](../xy/equivalent.md#结论)及[点对的两端分解](../xy/factor.md#结论)的记号。$P$ 为真空角时间律，$G$ 为普通全格点积，$G_u$ 为给定时间后的点积。已知
$$
      K_{xy}=\frac{G_u(x,y)}{G(x-y)},\qquad
       L_x=\frac{dQ_x}{dP}
$$
的所有固定正阶矩一致有界，$Q_x$ 是一端送到无穷后的物理单臂时间律。这里给一个**不含点对距离**的估计，允许只读任意一组时间，再加读远处的其它任意一组。

## 结论

写 $K^S_{xy},L_x^S$ 为两密度给定键集 $S$ 的时间后的条件均值。令 $B_r(x)$ 为最近端点到 $x$ 的最大范数距离小于 $r$ 的键，$B_r(x,y)=B_r(x)\cup B_r(y)$。取[普通严格幂](../xy/endpoint.md#结论)的 $1<p<3/2$，置 $d=2p-3/2>0$。对任意 $2\le q<\infty$、$\epsilon>0$，有
$$
 \boxed{\begin{aligned}
       \sup_{x,y,S}\mathbb E_P\big|K^S_{xy}-K^{S\cap B_r(x,y)}_{xy}\big|^q
                                 &\le C_{\beta,q,\epsilon} r^{-d+\epsilon},\\
       \sup_{x,S}\mathbb E_P\big|L_x^S-L_x^{S\cap B_r(x)}\big|^q
                                 &\le C_{\beta,q,\epsilon} r^{-p+\epsilon}.
 \end{aligned}}                                                      \tag{1}
$$
还可以将右侧条件均值中的 $S\cap B_r$ 换成任意在 $S\cap B_r$ 与 $S$ 之间的表。取 $S$ 为全部边即为重建估计。取 $S$ 全在端点盒以外，第二个读数为一，因而也控制外表本身的似然比。若 $r$ 为 $|x-y|$ 的固定小幂，外表偏差达一定门槛时还有[更好的尾界](exterior.md)。全部估计都适用于读完整的电缆半径路径，因为给定角时间后补出半径的核相同。

## 把另一端送远的误差

用 $c(P)$ 表普通整数荷矩，位置代表单位荷，$e$ 也代表一条有向真键的起点减终点。写 $a_{x+e}$ 为[一荷系数](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)，记
$$
         H_{x-y,e}=\operatorname{Cov}(C_{x-y},C_e),\qquad
             b_e(x)=\lim_{|w|\to\infty} H_{x-w,e}/G(x-w).
$$
这里 $C_P$ 是相应角余弦。对任意 $x,y,e$，有
$$
 \boxed{\quad
       \left|\frac{c(x+e-y)}{G(x-y)}-a_{x+e}\right|^2
                         \le C_\beta\,\frac{b_e(y)}{G(x-y)} .
        \quad}                                                       \tag{2}
$$
事实上[任意荷行列式 (3)](../../../ising-to-o-n/work/xy-threshold/rank.md#两对任意一荷)给
$$
   |c(x+e-y)G(x-w)-c(x+e-w)G(x-y)|^2
                         \le 2 H_{y-w,e}\, c(2x+e-y-w).
$$
用[移一条真键的荷](../../../ising-to-o-n/work/infrared/sharpness/charge.md#移动有限个单位荷)和同号配对，末因子至多 $C_\beta G(x-y)G(x-w)$。此处常数不依赖 $x$ 到 $e$ 的距离，只移动一条键。除以两个点积的平方，再令 $w$ 到无穷，用 $G(y-w)/G(x-w)\to1$ 即得 (2)。

取 $R=|x-y|\ge2$。由 (2) 对 $e,-e$ 的平均、[单臂的逐点预算 (1)](../xy/direction.md#结论)及[普通下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)，有
$$
     \left|\frac{H_{x-y,e}}{G(x-y)}-b_e(x)\right|
             \le C_\beta R^{-3/4}\log^C(2R)
                 \qquad\big(\operatorname{dist}(e,y)\ge R/3\big).
                                                                    \tag{3}
$$
相减也给角流即正弦积的同一误差。令 $A_r=B_{2r}(x,y)\setminus B_r(x,y)$。若 $R\ge r^{1/8}$，则
$$
          \sum_{e\in A_r}\frac{H_{x-y,e}}{G(x-y)}
                        \le C_\beta\log^C(2r).                      \tag{4}
$$
确实当 $R\ge r^8$，在各自端点周围对 $O(r^3)$ 条边用 (3)，总误差有界。单臂部分用[单源预算 (3)](../../../ising-to-o-n/work/xy-threshold/profile.md#单位源和温度预算)。当 $r^{1/8}\le R\le r^8$，用[逐对预算 (1)](../xy/direction.md#结论)，只需求半径 $R^{10}$ 内的和，且 $\log R\le 8\log r$。有限个小 $r$ 可增大常数。

## 新读一个壳

先在两种情形中统一写 $Z=K_{xy}$ 或 $Z=L_x$，$Q=ZP$。任取有限 $T\subset S$，新读的 $A=S\setminus T$ 均在 $A_r$，单端时取 $A_r=B_{2r}(x)\setminus B_r(x)$。其余已读表 $T$ 位置任意。写 $Z_T,Z_S$ 为条件均值。按[外圈的有序耦合 (11)](../xy/equivalent.md#外圈的均方代价)取 $u\le v$，使 $v$ 服从 $Q$ 在 $S$ 上的边缘，$u$ 服从 $Z_T P_S$，且在 $T$ 上两者相同。于是
$$
       \Pr(u_e\ne v_e)\le C_\beta
            \begin{cases}
               H_{x-y,e}/G(x-y)&\text{点对},\\
               b_e(x)&\text{单端}.
            \end{cases}                                             \tag{5}
$$
所引证明对 $T,S$ 的形状没有要求。先取共同的 $Q$ 过去，再对新坐标依次极大耦合。由格条件和似然比递增，每步改动概率由条件均值差支付。原律的条件均值对共同过去平均，至少为真空无条件均值。套用[逐边均值差 (7)](../xy/cable.md#逐边均值的费用)即得 (5)。

以下保留任意固定的 $q\ge2$，
$$
 \begin{aligned}
     \mathbb E_P |Z_S-Z_T|^q
           &\le\mathbb E_P Z_S^q-\mathbb E_P Z_T^q\\
           &\le (q-1)^2\mathbb E\big[Z_S(v)^{q-2}
                                     (Z_S(v)-Z_S(u))\big].
 \end{aligned}                                                      \tag{6}
$$
第一步用 $z^q-m^q-qm^{q-1}(z-m)\ge|z-m|^q$ 对 $z,m\ge0$，两侧分别求导即见。第二步在给定过去的真空律下记 $W=Z_S$，$m=\mathbb E W=Z_T$，则由 Hölder 和加权算术几何平均，
$$
     m\mathbb E W^{q-1}
       \le m^{q/(q-1)}(\mathbb E W^q)^{(q-2)/(q-1)}
       \le \frac{m^q+(q-2)\mathbb E W^q}{q-1}.
$$
故 $\mathbb E W^q-m^q\le(q-1)\operatorname{Cov}(W,W^{q-1})$。对过去的真空律平均该条件协方差，恰得耦合下的 $\mathbb E[Z_S(v)^{q-1}-Z_S(u)^{q-1}]$，再用单调性得 (6)。$q=2$ 时两步都是等号。

## 改动的费用

在 $v$ 上记 $F_{ij}$ 为只读 $S$ 以后给定时间的混合图点积。由[一键删除](../xy/envelope.md#热核的单边和割边)及[单端密度的有限窗极限](../xy/equivalent.md#有穷窗密度)，将 $v$ 的不同坐标逐一改回 $u$，总损失至多为 $\sum_{e\in A}\mathbf1_{\{u_e\ne v_e\}} W_e(v)$，其中
$$
   W_e(v)=C(1+\tau_e(v)^{-3/2})
      \sum_{(i,j):\{i,j\}=e}
      \begin{cases}
             F_{xi} F_{yj}/G(x-y) &\text{点对},\\
             F_{xi} L_j^S(v) &\text{单端}.
      \end{cases}
$$
每个因子都可使用较大的时间坐标表 $v$。因[两端分解 (1)](../xy/factor.md#结论)及[单端全部正矩](../xy/equivalent.md#结论)，$F_{ij}/G(i-j)$、$Z_S$、$L_j^S$ 在真空下各固定有限阶范数一致有界，条件化只须 Jensen。$v$ 的密度为 $Z_S$，故在它的律下仍成立，短时因子同样有全部固定正矩。于是每个固定 $h>1$ 有
$$
   \|Z_S(v)^{q-2} W_e(v)\|_h\le C_{\beta,h,q}
   \begin{cases}
        r^{-p} &\text{单端，或点对且 } r\le R/\log^3(2R),\\
        r^{-2p}(1+R)^{3/2}&\text{其它点对}.
   \end{cases}                                                       \tag{7}
$$
第一行的点对情形用[实际位移的相对差分 (2)](../xy/direction.md#在多项式小的量级上插值)消去远腿和分母。第二行用两个严格幂和普通下界。

在 (6) 对每个改动事件用 Hölder，(7) 的上界只须再乘 $\sum_{e\in A}\Pr(u_e\ne v_e)^{1-1/h}$。单端或 $R\ge r^{1/8}$ 时，由 (4)、(5) 和单臂预算，该和至多为 $C_\beta r^{3/h}\log^C(2r)$。若这时用 (7) 第二行，$R\le C r\log^3(2r)$，故该行至多 $C r^{-d}\log^C(2r)$。余下 $R<r^{1/8}$ 时，普通配对上界给 (5) 每项至多 $C r^{-2p}(1+R)^{3/2}$。因而这一壳的总代价至多
$$
          C_h r^3 (r^{-2p+3/16})^{2-1/h}
                  \le C_h r^{27/8-4p+2p/h} .
$$
因 $27/8-4p<-d$，总可取 $h$ 充分大。$x=y$ 时无需估计。

这些界都只用新坐标所在壳的半径。沿二进壳累加 (6) 中两项矩的差，再用 (6) 第一行于最初和最后的表，即得 (1)。无限集由条件期望收敛，任一中间表用条件 Jensen 或同一累加即可。
