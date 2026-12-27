# 一条弱桥与多枚真空圈之间的等高

**研究推导，待复核。** 沿用[实际真空圈](stock.md#结论)的 $N=3,4$、有效尺度、宽二荷纪录及 $q,p,\nu,\mathbb E,L_\gamma,K$。另取 W，在[有序两访](../frame/restart.md#结论)的未动开区 $D\Subset\{f>0\}$ 内取固定紧盒 $K$。有限并同理。$L$ 表 $W\to f$ 的定标时间，$B$ 为其真实终点除以 $s$。也可取无弱桥的真空版本，此时 $p=q,\ L=0$。下文把[接近同高的上界](../frame/adjacent.md#两枚接近同高)中只用两枚真二荷的模板加入有效尺度。

## 同时控制每枚圈

对 $t>0$ 令
$$
       H_t(\sigma)=\sup_{c\in\mathbb R}
                    \sigma\{x\in K:|x_1-c|\le t\},\qquad
       Z_t=H_t(L)+\sup_\gamma H_t(L_\gamma).
$$
对任意固定 $a\ge1$，
$$
                     \lim_{t\downarrow0}\limsup_s\|Z_t\|_a=0 .     \tag{1}
$$
对 $L$，$H_t(L)^2$ 由等高差至多 $2t$ 的时间对总量上控。按[有序两访 (1)](../frame/restart.md#结论)两种次序相加，极限在此二点空间对体积绝对连续。可先用支在 $D$ 内的连续紧支窗从上面盖住 $K$。因此一次平均下等高差趋零的时间对没有余量，所有固定阶由该桥总时间高矩插值。

对任意 $r>0$，记
$$
     Y_{r,t}=\sum_\gamma\iint
         \mathbf1_{\{|x-y|_\infty>r,\ |x_1-y_1|\le 2t\}}\,
                                          L_\gamma(dx)L_\gamma(dy).
$$
则
$$
              \big(\sup_\gamma H_t(L_\gamma)\big)^2
                               \le M_r M_*+Y_{r,t},
           \qquad M_*=\sup_\gamma L_\gamma(K),
$$
因为一枚圈在一条带内保留两枚时间，空间近的部分最多用一次该圈的最大胞时间 $M_r$。首项由[最大胞时间 (1)](stock.md#结论)随 $r\downarrow0$ 消失于各固定阶。

固定 $r$。给定 $p$ 后同圈二访的平均就是
$$
      \mathbb E_p^\circ\sum_\gamma L_\gamma(dx)L_\gamma(dy)
            =\frac{N}{4m^2}
              \langle z_i^2\bar z_j^2\rangle_p
                       \qquad(x=i/s,\ y=j/s)
$$
右端按格点质量读。确实用第一、第二实轴平方差，各圈均匀给色时同圈系数为 $2/N$，旋转到二荷给半份二荷二点。以[弱桥的垂直染色 (3)](stock.md#只用到的带内上界)换到 $q$，得
$$
              \limsup_s \mathbb E Y_{r,t}\lesssim_r t^{1/2}.
$$
具体在[接近同高的模板](../frame/adjacent.md#两枚接近同高)取 $d=s$ 及两处相反号真二荷，不带普通腿和弱端。固定第一位置时，其余相对布局总数至多 $C(t+s^{-1})s^3$，每份带内算子以 $b_s^2$ 计费；取上整二进高度并以该比例的平方根作监测费用。该处只要上界，真空不必有反射正性。由 $Y_{r,t}$ 受有限档 $Y_u$ 上控，固定 $r$ 时同样可插值至所有有限阶。先令 $t$ 再令 $r$ 趋零，即得 (1)。

## 非负标记表

对一批 $n$ 枚标记和整数 $r_0\ge3$，在一份实际样本中定义 $K^n$ 上的正测度
$$
   R_n=
       \sum_{A\subset[n]}\ \sum_{\mathcal P}
          L^{\otimes A}\,
             \sum_{(\gamma_J:J\in\mathcal P)}^{\ne}
                                      \prod_{J\in\mathcal P} L_{\gamma_J}^{\otimes J}.
                                                                    \tag{2}
$$
$\mathcal P$ 遍历 $[n]\setminus A$ 的分划，每块大小均属 $r_0\mathbb N_{>0}$。张量积各自按标记编号放回，空集项为一。无弱桥时只留 $A=\varnothing$。允许先把每个圈块的大小条件放宽到至少三。则对每个固定 $n$ 和 $a<\infty$，
$$
 \begin{aligned}
       &\sup_s\|R_n(K^n)\|_a<\infty,\\
       &\lim_{t\downarrow0}\limsup_s
           \|R_n\{\exists i\ne j:|x_{i,1}-x_{j,1}|\le t\}\|_a=0 .
 \end{aligned}                                                       \tag{3}
$$
仍可另剔除某标记与 $B$ 的等高，或与任一事后选定的高度相差至多 $t$ 的部分。

取 $\beta$ 满足 $2<\beta<3$、$\beta(3-\rho)>3$。置 $l_\gamma=L_\gamma(K)$，
$$
              U=1+L(K)+M_*+\sum_\gamma l_\gamma^\beta .
$$
由[三次以下的幂和 (2)](stock.md#结论)和弱桥时间界，$U$ 有全部固定阶矩。放开互异编号，每个圈块 $J$ 都至多付 $\sum l_\gamma^{|J|}\le U^{|J|}$，故首式成立。若只计至少有一块取 $l_\gamma\le b$ 的项，$0<b<1$，则任意固定阶还可乘因子 $b^{3-\beta}$。这同时处理格点零步圈和只在一个小胞有时间的圈。

对每一对接近等高的标记，先留住其中一枚位置，只限制另一枚。若后者在弱桥上，付 $Z_t$ 代替 $L(K)$。若在大小 $k$ 的圈块上，约束的中心可依赖所有其它位置，整个块至多付
$$
      \sum_\gamma l_\gamma^{k-1}\min(l_\gamma,Z_t)
             \le Z_t^{3-\beta} \sum_\gamma l_\gamma^{k-3+\beta}
             \le Z_t^{3-\beta} U^{k-2}.
$$
因为在每个固定编号及其它标记给定后，时间位置取乘积测度。这一界同时适用于一圈内部、不同圈和圈与弱桥之间的等高。结合 (1) 及 Hölder 即给 (3)。证明中未要求不同圈独立。

## 联合聚点

在 $K$ 内将各圈按 $l_\gamma$ 不增编号，补零。连同 $(B,L)$ 取任一按各坐标测度弱拓扑的联合聚点。质量界给紧性，可先选定边界，所有测度均先限制到紧盒再取极限。在极限中各个 $L_\gamma,L$ 的第一坐标投影几乎处处无原子，由 (1) 及开条带的下半连续性可知。

对固定连续测试，(2) 按该聚点直接取极限，包括与连续终点权的乘积，均值及任意固定矩也收敛。事实上只留前 $M$ 枚圈时是有限张量积。其余每枚 $l_\gamma\le(U/M)^{1/\beta}$，故尾部在每个固定阶至多 $C_{a,n}M^{-(3-\beta)/\beta}$。相同尾界在聚点上由有限截断传递。因而没有新的对角项。若对 (2) 的期望只在各第一坐标互异处已确定绝对连续的极限，(3) 便将它唯一延拓至整个标记空间。这里仍只是逐固定阶传递，未对格点的指数级数交换极限。
