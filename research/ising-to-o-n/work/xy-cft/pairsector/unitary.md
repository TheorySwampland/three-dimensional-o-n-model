# 第一色代数在每个物理荷上局部实现共形运动

**研究推导，待复核。** 用[相反荷的局部平移 (1)](sector.md)的条件和记号。用时空双锥作下标时，$\mathcal A$ 表第一色代数，$\mathcal F$ 表完整物理代数，$\mathcal K$ 为物理真空生成空间，$U_{\rm p}$ 为[正共形群恒等分支通用覆盖上的表示](../fixed/group.md)。取两个开双锥 $D\Subset O$。存在群单位元邻域 $\mathcal U$，使对每个 $g\in\mathcal U$ 都有酉
$$
       \boxed{\qquad V_g\in\mathcal A(O),\qquad
               V_g Z V_g^*=U_{\rm p}(g) Z U_{\rm p}(g)^*
                                  \quad (Z\in\mathcal F(D)).
                                                        \qquad}    \tag{1}
$$
沿分段光滑路径，只要 $D$ 的闭包在整个运动中始终留在 $O$ 内的正则时空图，也能用有限步得到 (1)。这里未断言局部酉本身构成表示。

另有全空间的结论。令 $M_X=\bigvee_D\mathcal A(D)$ 取遍一张 Minkowski 图的有界双锥。则
$$
                    U_{\rm p}(a)\in M_X
                           \qquad (a\text{ 任意时空平移}).        \tag{2}
$$
两式在 $\mathcal K$ 上成立，不只在第一色或磁真空扇区。

## 第一色小盘中的等距

对任一开双锥 $B$，$\mathcal A(B)$ 中有一列等距 $w_n$ 满足
$$
             w_n^* w_m=\delta_{nm}1,\qquad\sum_n w_nw_n^*=1 .
                                                                    \tag{3}
$$
只须在 $B$ 内取两只较小的同心水平双锥 $D_0\Subset D_1\Subset B$。记 $L=\mathcal A(D_0),\ N=J_1\mathcal A(D_1)J_1$，$J_1$ 为 $D_1$ 的物理模共轭。由[第一色的模图](../hitting/separate.md#先在一只盘及其整个外部取期望)，两者都约化 $\mathcal H_X$，在其中 $N|_{\mathcal H_X}=(\mathcal A(D_1)|_{\mathcal H_X})'$。因 $L\subset\mathcal F(D_0)$，$N\subset\mathcal F(D_1)'$，物理网的[内外分裂 (2)](../pulserow/annular.md#两个严格分开的边界)给乘法的正规同构 $L\bar\otimes N\simeq L\vee N$。限制到 $\mathcal H_X$ 仍忠实，因 $D_1$ 内与 $D_0$ 类空的小盒使物理真空分离此并。

在 $\mathcal H_X$，$L,N$ 分别及其并都有循环分离真空。单侧用第一色的局部循环及模共轭即可。如上述分裂证明，用并代数的自然正锥中忠实乘积态的向量，将此同构实现为到 $\mathcal H_X\otimes\mathcal H_X$ 的酉。于是 $\mathcal B(\mathcal H_X)\otimes1$ 拉回为 $N|_{\mathcal H_X}$ 的对易子中的保幺子因子。$\mathcal H_X$ 可分且无穷维，后一条仅看第一色二点即可。例如不同时刻的欧氏一腿向量，其 Gram 矩阵是 $(s_i+s_j)^{-2\Delta}$，由 Laplace 积分知任意有限个互异 $s_i>0$ 时正定。将一组基等分到可数个无穷子列给出 (3)，最后由 $\mathcal A(D_1)$ 限制的忠实性提升到 $\mathcal K$。

## 两个有满支撑的方向

先取 $D$ 为半径 $r$ 的水平双锥，$O$ 为半径 $r+\epsilon$ 的同心双锥。沿给定水平单位向量 $e$ 的位移记为 $\alpha_b$。在[局部收缩 (1)](sector.md)中可指定外盘为 $O$，并取足够小的 $|b|$。确实可令空间窗在半径 $r+\epsilon/3$ 内为一，支于半径 $r+2\epsilon/3$ 内。原始时间窗、耗散项和再作共同时间平移的宽度各取小于 $\epsilon/32$，$|b|<\epsilon/32$，则移动的 $D$ 始终满足[一侧 Ward (7)](sector.md#时间反演)的余量。收缩半群的真空系数非零可再缩小 $b$ 的范围。负 $b$ 用相反方向。

用所得收缩 $S_\theta$，$|\theta|<\delta$。有
$$
          \bigvee_\theta\operatorname{supp} S_\theta S_\theta^*
                  =\bigvee_\theta\operatorname{supp} S_\theta^* S_\theta=1 .
                                                                    \tag{4}
$$
若 $P$ 是第一式中缺的投影，$P\in\mathcal A(O)$ 且 $P S_\theta=0$。作用真空后，$\theta$ 的正能延拓及虚时间趋无穷给 $\omega(S_0)P\Omega=0$，真空分离得 $P=0$。另一式用 $S_\theta^*$ 即可。由强星连续性，稠密可数列 $\theta_n$ 已够。

在 $O$ 中取同时与 $D$、$\alpha_b D$ 类空的小开双锥，如靠近外沿且反向于位移的一只小锥。在其第一色代数取 (3)。于是
$$
          L_+=\sum_{n\ge1}2^{-n}w_n S_{\theta_n},\qquad
          L_-=\sum_{n\ge1}2^{-n}w_n S_{\theta_n}^*
$$
均在 $\mathcal A(O)$，各按正、反方向交织 $\mathcal F(D)$ 与 $\mathcal F(\alpha_bD)$。因 $L_+^*L_+=\sum 4^{-n} S_{\theta_n}^*S_{\theta_n}$，由 (4) 其核为零，$L_-$ 也一样。取极分解得两份等距 $W_\pm\in\mathcal A(O)$，仍按相应方向交织，因为绝对值与输入代数交换。

在 $\mathcal A(O)$ 内令 $T=W_- W_+$，$P_0=1-W_- W_-^*$，置
$$
          P=\sum_{n\ge0}T^nP_0 T^{*n},\qquad
          V=W_+P+W_-^*(1-P) .
$$
$P_0\le1-TT^*$，故是正交和，且 $P$ 与 $\mathcal F(D)$ 交换。由 $P=P_0+TPT^*$ 得 $W_-^* P W_-=W_+P W_+^*$。于是 $V$ 的两项分别将 $P,1-P$ 等距映至 $W_+P W_+^*$ 及其补，均按正向交织。故 $V$ 是 (1) 的酉。这一步未用对 $\mathcal F(D)$ 的相对对易子为因子。

## 局部群的十个方向

一般情形先用 Poincaré 变换把 $D$ 送为水平双锥，$O$ 中可取稍大的同心双锥。选中间同心双锥
$$
                 D\Subset D'\Subset D''\Subset O .
$$
令 $p$ 是一根水平平移的李代数元。当 $k$ 足够接近单位元，$k^{-1}\overline D\subset D'$，$k\overline{D''}\subset O$，且 $U_{\rm p}(k)$ 的共轭将 $\mathcal A(D'')$ 送入 $\mathcal A(O)$。最后一条由[局部群作用](../fixed/group.md#表示与局部几何)的磁限制为同色标量变换律，在一只较大物理盘中用真空分离提升即可。把前节在 $D'\Subset D''$ 上的平移酉作此共轭，得到 $\exp(b\,\operatorname{Ad}(k)p)$ 在 $D$ 上的实现。还可在 $D$ 外预留一份共同余量。

这些 $\operatorname{Ad}(k)p$ 张成十维李代数。具体地，它们的线性包对任意李代数元取括号封闭，因为每个固定的 $k$ 仍可左乘充分小的群元，再在零处求导。与旋转和推进取括号使所有平移都在其中。再取特殊共形同平移的括号，按[五维零锥矩阵 (2)](../fixed/group.md#十个实参数)，同向给伸缩，正交方向给其余 Lorentz 生成元。最后伸缩与特殊共形的括号给全部特殊共形方向。取十个成基的 $k_j$，十个相应单参数群依序相乘，在零参数的微分可逆，故覆盖单位元邻域。缩小此邻域，使全部部分积都留在预留的余量内。把十个局部酉按同样顺序相乘即得 (1)。整条紧路径可按局部余量取有限分段，运动中的双锥由两尖决定，在正则图内仍为双锥。

## 全空间平移

对固定水平位移 $b e$，用[单色收缩](sector.md#搬动一盘后去掉另一盘)的同一标度构造，在半径 $R$ 的盘内用单位盘上的位移 $b/R$ 再按物理伸缩放大。记所得收缩 $S_R\in M_X$。伸缩固定真空，故
$$
      \|(S_R-1)\Omega\|=\|(S_0(b/R)-1)\Omega\|\longrightarrow0 ,
$$
右侧用单位盘上原收缩半群在零的强连续性。对任一固定有界局部物理算子 $Z$，充分大 $R$ 时
$$
          S_R Z\Omega=\alpha_b(Z)S_R\Omega
                                     \longrightarrow U_{\rm p}(b e)Z\Omega .
$$
由循环性和收缩性，强极限为这一平移酉。Lorentz 变换保持全局第一色代数，故任一类空位移的平移酉也在其中。任一时空位移都是两个类空位移之和，得 (2)。
