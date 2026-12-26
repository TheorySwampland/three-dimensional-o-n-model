# 同号的反射范数控制全部跨窗余圈

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$。取[宽二荷纪录](wide.md)及[同图开链和余圈](ground.md#跨窗和)的记号。前者允许 $1<\rho<3$。下面把[跨窗矩 (5)](ground.md#标记计数)传回每个固定阶的格点求和，无需在格点截去小圈。固定阶的一致可积性不要求 W。使用 W 时才取阶乘界。

## 镜前的同号标签

用 $z=s^1+\mathrm i s^2$。先取任一有限反射正的零场铁磁球面图，反射为 $\theta$。表 $T$ 由半侧的 $z,\bar z$ 标签组成，允许重复和各自使用非负窗。记 $M(T)$ 为乘积的期望，$T^*$ 为反射位置并取共轭的表，写
$$
              N_\theta(T)=M(T+T^*) .
$$
这里加号表示并表。若 $P,Q$ 只含正标签，则
$$
    \boxed{\quad N_\theta(T+P+Q)N_\theta(T)
             \le 4^{|P||Q|}N_\theta(T+P)N_\theta(T+Q) .\quad}        \tag{1}
$$
两者都只含负标签时亦成立。与[圆周的反射偶极 (2)](../../embedding/association/harmonic-fold.md#同号的乘积上界)相比，常数放宽，不要求不同方向分块的振幅格条件。

对正标签 $x,y$，先冻结 $T+T^*$，在[根号交换 (1)](../stair/even.md#交换)左表再放 $x,y,x^*,y^*$，指定 $x$。与 $y$ 同时转移违反总荷平衡，故
$$
     \sqrt{N_\theta(T+x+y)N_\theta(T)}
         \le\sqrt{N_\theta(T+x)N_\theta(T+y)}
                            +M(T+T^*+x+y^*).
$$
末项由反射 Cauchy 至多为前项。平方后逐格相乘即得 (1)，连通正耦合且窗非零时分母严格正。一般情形可对反射两侧作对称的正耦合逼近，例如给全图加相同小正耦合，跨面项由两半总自旋的内积保持反射正性。零窗项直接成立。

## 有磁窗的两团

回到[偶周期磁化率端点和相应选态](../continuation/README.md#阈值态与单位)。记 $g=g_R,\ b=b_R$。取两组点表 $i_1,\ldots,i_r$ 和 $j_1,\ldots,j_s$，同组位置可任意接近或重合。设位置在固定宏观紧区，两组能由一坐标面隔开，距面均至少 $c R$。另有固定有限枚普通磁窗腿之积 $F$，每根用 $z$ 或 $\bar z$，窗权非负，支在该紧区，逐点至多 $C/(R^3\sqrt g)$。则
$$
    \boxed{\quad
      0\le\left\langle F
             \prod_{\alpha=1}^r z_{i_\alpha}^2
             \prod_{\beta=1}^s\bar z_{j_\beta}^2\right\rangle
                        \le C_{F,r,s,c} b^{r+s} .
         \quad}                                                     \tag{2}
$$
这里常数对符合相同窗界的表统一。先固定 $R$，取足够大的偶周期体积。

取分离面附近一张坐标半整反射面，周期图用该面和其对面。将普通窗逐枚拆到两半，各半窗可逐点放大到该侧固定倍数大盒上的常权 $C/(R^3\sqrt g)$，因为放大前后的带号展开逐项非负。盒可取到足够大，使镜面附近半侧留有任意固定个间距 $\gtrsim_F R$ 的轴点邻域。反射 Cauchy 后只须处理半侧表 $T$ 加 $r$ 枚同号二荷的反射范数，$T$ 为这一侧放大后的普通窗标签。需要
$$
           N_\theta(T)\asymp_F1,\qquad
           N_\theta(T+2i)\lesssim_{F,c} b^2 .                       \tag{3}
$$
第一式上界由普通抽对及行和。第二式只含 $i$ 和 $\theta i$ 两处二荷，各距另一处 $\gtrsim c R$，直接用[允许磁窗经过的分离界 (1)](../offdiagonal/window.md#结论)，必要时在该界内把纪录指数放大到 $3/2$ 与三之间。

为证下界，在该侧距镜面 $\delta R$ 处选 $|T|$ 个中心，沿面有固定的正比例间隔，与 $\delta$ 无关。各中心和自身镜像附近各取一座半径 $\eta\delta R$ 的小盒，分别限制相应窗腿及其反射腿。先取 $\delta>0$ 充分小，再取 $\eta>0$ 充分小。盒内相应的正负对普通二点至少为 $c_0 g_{\lfloor 2\delta R\rfloor}\gtrsim g/\delta$，依次用[轴点邻域 (7)](../../large-charge/endpointspread.md#辅助半径)的局部比较、[固定倍率倍增 (6)](../twoplane/envelope.md#二荷纪录处的普通轴值)及[目标轴值的尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。这里 $c_0$ 可取绝对小常数，因为先取定 $\delta$ 后能再缩小 $\eta$。跨不同对的普通配对至多 $C_F g$。由[多枚辅助偶极 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)的同一归纳，这些标签的期望至少为各指定二点之积乘固定正数。该归纳只用不同对交叉边与本对二点的比值足够小，允许各对独立反转符号。在各小盒求和给 $N_\theta(T)\gtrsim_F1$。空表时直接取一。

现在用 (1) 逐枚添加二荷。由 (3)，已有 $u$ 枚时再加一枚，反射范数平方至多乘 $4^{4u} C_{F,c} b^2$。两侧开根相乘得 (2)。这一步常数可随阶数的平方指数增长，只用于固定阶。

## 不同圈各取两枚标记

取 $a$ 对端窗同为 $h$ 的指定开链，在剩余时间表上抽真空圈，写 $\mathcal E_{a,R}$ 表这份未归一积分。定义
$$
 X_{\gamma,R}=L_{\gamma,R}(v)L_{\gamma,R}(w),\qquad
 S_R=\sum_\gamma X_{\gamma,R}.
$$
$v,w$ 为支撑间距为正的非负有界紧支窗。对每个固定正整数 $q$，
$$
     \sup_R\mathcal E_{a,R}
           \sum_{\gamma_1,\ldots,\gamma_q}^{\ne}
                 \prod_{\ell=1}^q X_{\gamma_\ell,R}<\infty,\qquad
     \sup_R\mathcal E_{a,R} S_R^q<\infty .                           \tag{4}
$$

先假设 $v,w$ 能用一坐标面分开并留正空带。固定 $i_\ell/R\in\operatorname{supp} v$ 和 $j_\ell/R\in\operatorname{supp} w$。读出 $q$ 枚不同余圈，每枚各带相应两点的时间。由[指定圈公式 (2)](../insert/sample.md#真空圈的大小)，联合积分是同表指定磁配对和 $q$ 份双边圈的读数，每圈另乘 $N/2$。在
$$
       \left\langle X_h^{2a}\prod_{\ell=1}^q
                            z_{i_\ell}^2\bar z_{j_\ell}^2\right\rangle
$$
中保留这一配对即可上控它，常数只依赖 $a,q,N$，这里 $X_h$ 是[磁单位的实端窗](ground.md#跨窗和)。实腿与两种平面荷颜色的内积均正，其余项非负。展开 $X_h$ 为正负荷的非负组合，每项由 (2) 至多 $C b^{2q}$。恢复 $2q$ 枚定标时间并对点求和即得 (4) 首式。

对 $X_{\gamma,R}\le1$ 的圈，$q$ 次幂按编号相等关系合并，同一圈的幂改为一次只会增大，用首式的各较低阶即可。其余圈的 $X_{\gamma,R}$ 总和至多为 $C\sum_\gamma L_{\gamma,R}(K)^k$，$K$ 为覆盖两窗的固定紧盒，$k$ 取充分大的固定偶数。由[余圈的高次和](ground.md#保留余图占用)得次式。这里高次和的分离项只用带磁窗的固定阶格点上界，不需要 W。一般 $v,w$ 各拆成有限个小盒，每对盒可单独选一张坐标面。先用次式及三角不等式，再由次式得首式即可。

## 细小圈的权消失

仍取覆盖两窗的 $K$。当 $\epsilon\downarrow0$ 时，
$$
      \limsup_R\mathcal E_{a,R}
         \sum_{L_{\gamma,R}(K)\le\epsilon} X_{\gamma,R}
                            \lesssim_a \sqrt\epsilon .               \tag{5}
$$
事实上 $a=0$ 时由[长圈一次开根 (3)](wide.md#细小圈与长圈)得到 $C\epsilon$。一般时，把所选一枚圈先读完，其后的余表记为 $p=\mathbf1-T^\gamma$。按共同时间的配分比相消，左边等于先在 $a=0$ 的图上按该圈求和，再乘 $p$ 下的指定 $a$ 条桥总质量。该质量为 $\langle X_h^{2a}\rangle_p/(2a-1)!!$，平方由 Jensen 至多为 $C_a$ 倍的 $2a$ 条桥总质量。对一枚圈的带权测度用 Cauchy，第一因子由 $a=0$ 的估计，第二因子把 $2a$ 条桥换回先读再用 (4)，即得 (5)。这里 $X_h$ 在 $p$ 上含实际半径，窗权仍用初图单位。

沿[共同编号](ground.md#保留余图占用)的子列，(5) 及 (4) 给
$$
          \lim_{M\to\infty}\limsup_R
                 \mathcal E_{a,R}\left(\sum_{\gamma>M}
                                 X_{\gamma,R}\right)^l=0
                  \qquad(1\le l<\infty).                            \tag{6}
$$
先用 (5) 与高阶界插值。其余超过 $M$ 号的圈中只要还有一枚满足 $L_{\gamma,R}(K)>\epsilon$，则排序权的 $k$ 次和至少为 $M(c_K\epsilon)^k$。该事件趋于零，再用 (4)。

## 固定阶先作全部格点求和

取连续紧支窗 $v,w,f$。在[跨窗矩 (5)](ground.md#标记计数)中，用格点占用和 $\mathcal E_{a,R}$ 定义 $M_{R;a,q,p}$ 和 $M^\ne_{R;a,q,p}$。则对任意固定 $a,q,p$ 有
$$
       M_{R;a,q,p}\longrightarrow M_{a,q,p},\qquad
       M^\ne_{R;a,q,p}\longrightarrow M^\ne_{a,q,p} .                 \tag{7}
$$
确实，先截到 $M$ 个圈，只用有限份占用及其局部质量的高矩即可。尾项至多
$$
 q\left(\sum_{\gamma>M} X_{\gamma,R}\right)
       S_R^{q-1}\left[L_{*,R}(f)+q\max_\gamma L_{\gamma,R}(f)\right]^p
$$
于 $q\ge1$。用 (6)、(4)、余圈高次和及[开链固定阶时间界](../offdiagonal/separate.md#真实时间的高阶界)即趋零。开链时间这里只在每个固定桥数及零场使用，按该文[固定桥数的分格](../offdiagonal/separate.md#先处理固定桥数和纵场)只用分离标记的物理矩上界。

因此 W 下 (7) 左边的上极限也满足[跨窗阶乘界](ground.md#标记计数)。同一证明可保留额外时间标记的位置及其在各条开链、各枚已选圈上的分派。对于每枚选中圈带至少一对分离标记的联合分布，不会在格距极限中损失小圈的质量。没有把格点的无穷指数级数逐项取极限。
