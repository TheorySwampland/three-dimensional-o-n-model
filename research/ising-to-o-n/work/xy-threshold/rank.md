# 假设温带中一荷的渐近秩一与平方可和余项

取三维最近邻铁磁 XY 模型的零场自由立方盒极限 $\mu_\beta$，记 $z_x=e^{\mathrm i\theta_x}$，以 $x$ 同时表示一个单位荷，写
$$
 Z_p=e^{\mathrm i p\cdot\theta},\quad C_p=\cos(p\cdot\theta),\quad
 c(p)=\mu_\beta Z_p,\quad G(x)=c(0-x),\quad X_R=\sum_{x\in Q_R}G(x).
$$
其中 $0-x$ 表示原点的单位荷减 $x$ 处的单位荷，$\tau_x p$ 为平移后的荷。下文所有格点荷均为有限支撑的整数荷。

## 结论

假如 $\beta_\chi<\beta_m$，那么在两者之间几乎每个 $\beta$ 上，对每个总荷为一的 $p$，均存在常数 $0<a_p<\infty$，$a_0=1$，使得对所有这样的 $p,q$，
$$
 \boxed{\qquad
   c(p-\tau_x q)=a_p a_q G(x)+E_{p,q}(x),\qquad
   \sum_x |E_{p,q}(x)|^2<\infty,\qquad
   E_{p,q}(x)=o(|x|^{-3/2}).
 \qquad}                                                            \tag{1}
$$
特别地，左端除以 $G(x)$ 后沿所有方向趋于 $a_p a_q$。这些常数不随整个模板的平移或格点旋转、反射而变化。没有选择磁场标度子列。

在同一满测集上，任意实有界局部 Borel 读数 $F$ 都有两个实常数 $u_F,v_F$，使得对所有 $|b_x|\le1$，
$$
 \boxed{\quad
 \frac1{\sqrt{R^3 X_R}}
 \sum_{x\in Q_R} b_x
    [F\circ\tau_x-\mu_\beta F-u_F X_x-v_F Y_x]
   \longrightarrow0
 \quad\text{在每个有限阶 }L^s .
 \quad}                                                            \tag{2}
$$
这里 $X_x=\cos\theta_x,Y_x=\sin\theta_x$，$X_R$ 中的下标 $R$ 是盒半径。$u_F,v_F$ 唯一。故即使不知方差定标自旋场的子列极限是否高斯，固定有限窗在这个定标下也只能给出原始两分量的线性组合。本文为研究推导，尚待复核。不能把几乎每温度的结论直接用于 $\beta_\chi$ 或 $\beta_m$。

## 两对任意一荷

对总荷相同的一对 $p,p'$ 和另一对 $q,q'$，假定四者总荷都为一。[四腿行列式](../infrared/sharpness/charge.md#有限图的行列式界)对整组荷仍给出
$$
 \left|c(p-q)c(p'-q')-c(p-q')c(p'-q)\right|^2
 \le 2\operatorname{Cov}(C_{p-p'},C_{q-q'})\, c(p+p'-q-q') .             \tag{3}
$$
事实上在[双定向数](../switch/identity.md#定向数)的权下，令 $d=p-p',e=q-q'$。$N_{d+e}-N_{d-e}$ 的平方范数是 $2\operatorname{Cov}(C_d,C_e)$，与 $N_{p+p'-q-q'}$ 的内积正好给出行列式，允许整体反号。后者平方范数为最后的 $c$，于是得到 (3)。不要求各个单位荷不重叠。

用[有限移荷](../infrared/sharpness/charge.md#移动有限个单位荷)把固定模板在其自身附近归并。对
$$
                r_p(x)=\frac{c(p-x)}{G(x)}
$$
有一致正上下界，允许依赖模板与正紧温区。还由[同号配对](../switch/identity.md)
$$
  c(p+0-x-y)\le C G(x)G(y),\qquad
  c(p+0-\tau_x q-x)\le C G(x)^2.                                     \tag{4}
$$
在 (3) 取左端为 $p,0$，右端为 $x,y$，用 (4) 得
$$
 G(x)G(y)|r_p(x)-r_p(y)|^2
     \le C\operatorname{Cov}(C_{p-0},C_{x-y}).                           \tag{5}
$$

## 在一个长键插入下移动局部测试

令 $d=p-0$，取实现 $d$ 的固定近邻边组 $E$，长度 $l\ge1$。若 $d$ 为零荷则后面的比值已恒为一。对任意中性荷 $k$ 及 $L\ge2$，有
$$
 0\le\operatorname{Cov}(C_d,C_k)
 \le C L^{l-1}
 \left[\sum_{e\in E}\operatorname{Cov}(C_e,C_k)\right]^{1-1/L}.
                                                                         \tag{6}
$$
常数可在正紧温区上一致。证明沿用[局部增强](support.md#有限图局部增强)，只把场增量换成与 $C_k$ 的协方差，且始终在有限图取普通零场。具体地将 $E$ 内各键增强 $s$，记相应协方差 $H_e(s)=\operatorname{Cov}_s(C_e,C_k)$。$Z(s)^2 H_e(s)$ 对各耦合有非负幂级数。取 $0\le s\le a/L$，$a$ 为温区下端。逐系数 Hölder 给 $H_e(s)\le C H_e(0)^{1-1/L}$，因 $(1+s/J_e)^L\le e$，只需在另一端把固定的 $E$ 增强固定倍数。常数与 $k$ 无关。令 $W=\sum_{e\in E} C_e$，则
$$
 \operatorname{Cov}(e^{aW/L},C_k)
 =\mu_\beta(e^{aW/L})\int_0^{a/L}\sum_{e\in E}H_e(s)\,ds .
$$
指数的余弦展开中 $C_d$ 的系数至少 $c L^{-l}$，其余协方差非负，得到 (6)。最后取自由极限。

定义
$$
      S_R(p)=\sum_{x,y\in Q_R}\operatorname{Cov}(C_{p-0}, C_{x-y}).
$$
固定 $[a,b]\subset(\beta_\chi,\beta_m)$，取 $L=10\log(2R)$。对 $z\ge0$ 有 $z^{1-1/L}\le e^2(z+e^{-2L})$。由 (6) 对 $x-y$ 分组，再把 $x$ 平移回原点，
$$
  S_R(p)
   \le C L^{l-1}\left[
       1+\sum_{w\in Q_{2R}}\sum_{\text{所有近邻键 }e}
                         \operatorname{Cov}(C_e,C_{0-w})\right].
$$
每个固定模板的平移重数有界，误差只计了 $O(R^6)$ 次。由温度积分和非负性，
$$
 \int_a^b\frac{S_R(p)}{X_R}\,d\beta\le C_p(\log(2R))^l .               \tag{7}
$$
确实 $X_{2R}\le C X_R$。以 $X_{2R}$ 作分母后，键和在有限盒对数导数上积分，上界至多 $C\log(2R)$，因盒内对应行和介于一与 $|Q_{2R}|$ 之间。Fatou 即给所需无限图上界。这一步不需要逐温度交换微分与极限。

## 比值有极限

从此固定 (7) 推出的几乎处处温度。对每个模板用 Markov 与 Borel–Cantelli，得到 $R=2^j$ 时
$$
      S_R(p)\le C_{\beta,p}(1+j)^{l+2} X_R.
$$
写 $b_j=X_{2^j}^{-1}\sum_{x\in Q_{2^j}}G(x)r_p(x)$。由 (5) 的加权方差恒等式，
$$
 \sum_{x\in Q_{2^j}}G(x)|r_p(x)-b_j|^2
 \le C_{\beta,p}(1+j)^{l+2},\qquad
 |b_{j+1}-b_j|\le
   \frac{C_{\beta,p}(1+j)^{(l+2)/2}}{\sqrt{X_{2^j}}}.                  \tag{8}
$$
第二式只需把大盒的平方误差留在小盒上。由[二点倒数和](../infrared/inverse.md)，$X_{2^j}\gtrsim2^{3j/2}$，因此 $b_j$ 收敛至某个 $a_p$。由 $r_p$ 的界知 $a_p$ 严格正且有限。再由 $X_{2^j}\lesssim 2^{2j}$，对 (8) 的尾项在 $j\le i\le2j$ 用 $X_{2^i}\ge X_{2^j}$，在 $i>2j$ 用指数下界。于是
$$
         \sum_{x\in Q_{2^j}}G(x)|r_p(x)-a_p|^2
                       \le C_{\beta,p}(1+j)^{l+4}.                     \tag{9}
$$
立方群不变性由平均的定义直接得到。对整个模板作固定平移时，$c(p-x)$ 的求和域只需作相反平移。边界差有 $O(2^{2j})$ 个点，每项为 $O(2^{-j})$，除以 $X_{2^j}$ 便消失，故平移不变性也成立。

## 平方可和误差

在 (3) 左右两端分别取 $p,0$ 和 $\tau_x q,x$。由 (4)，
$$
 \left|c(p-\tau_x q)-G(x)r_p(x)r_q(-x)\right|^2
           \le C \operatorname{Cov}(C_{p-0},\tau_x C_{q-0}).           \tag{10}
$$
右端由[中性协方差可和性](../infrared/neutral.md)在共同满测集上可和。另一方面，(9) 和 $G(x)\lesssim |x|^{-1}$ 给
$$
            \sum_x G(x)^2 |r_p(x)-a_p|^2<\infty ,
$$
只须对二进壳用一份 $G$ 的上确界。因 $r_p,r_q$ 有界，(1) 的平方可和部分得证。

说明怎样将其加强到逐点。取 $p,q,0$ 及其全部格点旋转反射像的有限表，为每个标签 $v$ 定义 $U_v=Z_v-a_v z_0$。$E_{p,q}(x)$ 可以由以下三类二点之和表示，均平方可和，
$$
 \mu_\beta(U_p\overline{\tau_x U_q}),\qquad
 a_p\mu_\beta(z_0\overline{\tau_x U_q}),\qquad
 a_q\mu_\beta(U_p\bar z_x).
$$
第一类是 $E_{p,q}$ 减去后两项。要避免交叉读数作反射后出现未减去的 $G$，先处理第一类，再单独处理后两项。

对第一类，有限表在空间反射下封闭。按[中性协方差的远尾证明](../infrared/neutral.md#三维点态及全部远尾)，设 $S_j$ 是所有第一类二点在 $|x|_\infty\ge2^j$ 上的绝对值上确界，$D_j$ 为这些二点在 $2^{j-1}\le |x|_\infty\le 2^{j+2}$ 上的平方和的平方根。小立方体平均和离对角一步差分给出
$$
 S_j\le C\epsilon^{-3/2}
        \sup_{i\ge j}2^{-3i/2}D_i+C\epsilon S_{j-h}
$$
其中 $h$ 是固定整数。第一项只把原证明中的一次平均换成 Cauchy–Schwarz。固定充分小 $\epsilon$ 后，$2^{3j/2}S_j$ 的递推系数小于一且外加项趋零，故第一类为 $o(|x|^{-3/2})$。

后两项记为 $f(x)$，忽略固定常数。由 (9)，$R=2^j$ 时有
$$
 \sum_{R/2\le |x|_\infty\le4R}|f(x)|^2
                      \le C R^{-1}(1+j)^{l+4}.
$$
在 $R\le|x|_\infty\le2R$ 的固定小邻域，$f$ 沿每根坐标轴的三次单位差分至多 $C R^{-4}$。确实以绝对值最大的坐标为时间，留正比例的空带，法向差分的乘子是 $1-e^{-E}$，切向的模为 $|1-e^{\mathrm i p_i}|\le C E$，最后一步由[联合谱锥](../ward/flux/cone.md)。三次差分乘空带转移的算子范数至多 $C R^{-3}$。两端镜像二点均由[块最大相关](../continuity/maximal.md)至多为 $C/R$，各付平方根。

取 $m=\lfloor R^{3/4}\rfloor$，用支在 $[0,m]$、总和一、一二阶矩为零、各项绝对值至多 $C/m$ 的一维有符号权，在三根轴依次作平均。这种权可取为 $m^{-1}$ 乘 $k/m$ 的二次多项式，解三个矩方程即可，矩阵收敛至 $[0,1]$ 上前三个单项式的可逆 Gram 矩阵。离散 Taylor 公式逐轴给出误差至多 $C m^3 R^{-4}$。平均量由上面的平方和至多为 $C m^{-3/2}R^{-1/2}(1+j)^{(l+4)/2}$。两项都是 $o(R^{-3/2})$。这就完成了 (1)。由于 $|x|^{3/2}G(x)\to\infty$，也得到逐点比值的结论。

## 任意有界局部读数

先取固定一荷三角多项式 $P=\sum c_p Z_p$，令 $a(P)=\sum c_p a_p$。由 (1)，$U=P-a(P)z_0$ 的自配对平方可和，所以
$$
 \sup_{|b_x|\le1}\left\|\sum_{x\in Q_R}b_x U\circ\tau_x\right\|_2^2
 \le C R^3 \sum_{x\in Q_{2R}}|\mu_\beta(U\overline{\tau_x U})|
 =o(R^{9/2}).
$$
最后一步先去掉任意固定内盒，再对尾部用 Cauchy–Schwarz。因为 $X_R\gtrsim R^{3/2}$，除以 $R^3 X_R$ 得到趋零。[局部总荷的行和界](local.md#任意点集上只付一个行和的平方根)取 $q=1$，用 $X_{2R}\le C X_R$，给出归一后的任意更高阶范数有界。由插值，趋零结论对所有有限阶矩都成立。

若取 $b_x=1$，则磁窗本身的归一二阶矩有一致正下界，因每个 $x\in Q_R$ 至少由 $(R+1)^3$ 对窗内点之差得到。故 $a(P)$ 唯一。也由同一行和界，$|a(P)|\le C_D\|P\|_\infty$ 对给定支撑 $D$ 成立。于是对连续一荷函数可以按上确界逼近并得到相同结论。逼近时先作普通三角多项式逼近，再沿共同旋转作一荷投影。

任取有界 Borel 一荷读数 $F$，其零场 Gibbs 条件更新 $\gamma_D F$ 只读外邻，连续且仍是一荷。更新差的有限阶范数按[条件中心化](../continuity/factorial.md#条件均值为零的部分)在涂抹前为 $O(R^{3/2})$，按磁窗归一后消失。这给出 $a(F)=a(\gamma_D F)$。对实读数的 $\pm1$ 两部分取共轭合并，写成 $u_F X+v_F Y$。由[中性读数的小幂损失和其余荷的控制](window.md#磁窗定标下的投影)，其余中心化部分全部消失，(2) 得证。两个系数的唯一性由零场内部旋转及磁窗的正二阶下界直接得到。

## 适用范围

(1) 的温度输入有两处。局部中性协方差需要可和，(7) 以后又对温度排除了一个零测集。这些输入没有在指定的 $\beta_\chi$ 证明。由[严格端点下界](../large-charge/strictendpoint.md)已知 $\beta_\chi$ 有 $X_R/R^{3/2}$ 无界的子列，这本身并不提供缺少的两个温度输入。结论 (2) 排除了候选温带几乎处处在相同磁窗定标下出现独立于自旋的另一支固定局部磁场，仍未排除温带。
