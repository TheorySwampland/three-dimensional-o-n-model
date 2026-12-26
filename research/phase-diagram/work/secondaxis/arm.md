# 一枚场腿的两种角响应与单臂一访概率的定量界

**研究推导，待复核。** 三维最近邻铁磁 XY，假设 $\beta_\chi<\beta_c$，在开区间内几乎每个 $\beta$ 取零场全格自由态。沿用[单荷系数](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)，用格点名兼记相应的单位荷，$o$ 为原点，写
$$
 G(x)=\langle \cos(\theta_x-\theta_o)\rangle_0,\quad
 g(R)=G(R e_1),\quad
 a_P=\lim_{|y|\to\infty}
        \frac{\langle\cos(P\cdot\theta-\theta_y)\rangle_0}{G(y)}
          \quad\left(\sum_iP_i=1\right).
$$
令 $A(x)=a_{2x-o}$，即从原点出发的[普通无限臂的一访概率](../../../ising-to-o-n/work/xy-threshold/fusion.md)。距离用最大范数。

## 结论

所有 $R=|x|\ge2$ 都有
$$
 \boxed{\begin{aligned}
 A(x)&\gtrsim_\beta \frac{R}{\log^C(2R)}G(x)^2
                     \gtrsim_\beta R^{-2+\epsilon},\\
 \left|\log\frac{A(x+w)}{A(x)}\right|
       &\lesssim_\beta |w|\frac{\log^2(2R)}{R}
                         \qquad (|w|\le R/4).
 \end{aligned}}                                                     \tag{1}
$$
其中第一行的 $\epsilon>0$ 用到[磁化率端点每个分离点的严格下幂](../../../ising-to-o-n/work/xy-cft/axis/strict.md)及 Ginibre。除第二个不等式以外，(1) 只须已有的粗多项式下界。

另有保留全部方向的平均版本。对任意 $[u,v]\subset(\beta_\chi,\beta_c)$，
$$
       \boxed{\qquad
       \int_u^v\sum_{1\le |x|\le R} \frac{G(x)^2}{|x|^2 A(x)}\,d\beta
                         \le C_{u,v} \log(2R) .
       \qquad}
                                                                    \tag{2}
$$
式 (1) 的第二行与下文对位置可变模板的 (5) 还适用于 $\beta=\beta_\chi$，无须假设开温带存在。在 (5) 的右侧，端点需将 $M$ 换成它的某个固定正幂。定性的[全部方向反向单臂极限](../../../ising-to-o-n/work/xy-threshold/dormant/cone.md#结论)已覆盖闭温带。这里补充空间变化率和 (2) 的温度积分。

## 和角与差角的交叉项

任取有限铁磁 XY 图，允许非齐次非负场 $h_i X_i$，$X_i=\cos\theta_i$。记
$$
 F_{ij}=\langle\cos(\theta_i-\theta_j)\rangle,\qquad
 Q_{ij}=\langle\cos(\theta_i+\theta_j)\rangle,\qquad
 M_i=\langle X_i\rangle,\qquad H_{ix}=\operatorname{Cov}(X_i,X_x).
$$
同一场上有
$$
      |M_j H_{ix}-M_i H_{jx}|^2
          \le (\partial_{h_x} F_{ij})(\partial_{h_x} Q_{ij}).       \tag{3}
$$
确实，取两份独立样本 $\theta=\alpha+\gamma,\theta'=\alpha-\gamma$。对整数表 $P,Q$，核
$$
 B(P,Q)=2\mathbb E[\sin(P\cdot\alpha)\sin\alpha_x
                          \sin(Q\cdot\gamma)\sin\gamma_x]
$$
在同一模二类上半正定。将普通键与场腿的双角权展开为两套相同的余弦积，系数非负，每项给两份相同积分的外积，见[能量的双角展开](../../../ising-to-o-n/work/embedding/energy.md#精确比较)。对角正是 $\partial_{h_x}\langle\cos(P\cdot\theta)\rangle$。在 $P=i-j,Q=i+j$ 取交叉项，用
$$
 2\sin(\alpha_i-\alpha_j)\sin(\gamma_i+\gamma_j)
             =\cos(\theta'_i-\theta_j)-\cos(\theta_i-\theta'_j),
 \qquad 2\sin\alpha_x\sin\gamma_x=X'_x-X_x,
$$
反射使单个正弦均值为零，故交叉项就是 $M_j H_{ix}-M_i H_{jx}$。二阶子式给出 (3)。

先取齐次正场的自由穷竭，再令 $h\downarrow0$，记 $M=M_\beta(h)$。对有向近邻键 $e=ij$，用[同一单源温度响应](../../../ising-to-o-n/work/xy-threshold/profile.md#单位源和温度预算)记
$$
 b_e(x)=\tfrac12(a_{x+i-j}+a_{x-i+j})-g(1).
$$
按[正场的一端](../../../ising-to-o-n/work/xy-threshold/separation.md#正场的一端)，
$$
 \frac{\partial_{h_x}F_{ij}}{M}\longrightarrow b_e(x),\qquad
 \frac{\partial_{h_x}Q_{ij}}{M}\longrightarrow\tfrac12 a_{i+j-x}.
$$
这里偏导始终只改动 $x$ 一处。第二式中总荷三项为 $O(M^3)$，可用[同号腿的场比较 (2)](../../../ising-to-o-n/work/xy-cft/amplitude/source.md#把二荷窗的矩带入正场)，乘积项 $M Q_{ij}$ 为 $o(M)$。零场无磁化且 $H_{ix}\to G(i-x)/2$。因此
$$
       \boxed{\quad
      |G(i-x)-G(j-x)|^2\le 2 b_e(x)\,a_{i+j-x}.
       \quad}                                                       \tag{4}
$$
这一步保留了真实普通二点的差，可以直接与指定位置的响应上界配合。

取 $x=o$ 作 (4) 的源。用 $v$ 记待估的位移，$|v|=R$。沿一根最大坐标向外走 $D R$ 步，$D$ 是充分大的固定整数。由[位置比较](../../../ising-to-o-n/work/infrared/reflection.md)和[轴向尺度比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，末点的 $G$ 至多为 $g(3R)/2\le G(v)/2$。所以至少有一步 $ij$ 上 $|G(i)-G(j)|\gtrsim G(v)/R$。按[逐位置温度预算 (1)](../xy/direction.md#结论)，
$$
             b_{ij}(o)\lesssim_\beta \log^C(2R)/R^3 .
$$
另一方面[近邻移荷](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)给 $a_{i+j-o}\lesssim_\beta A(i)$，而[一访概率的逐坐标单调性](../../../ising-to-o-n/work/embedding/association/relative.md#以访问概率抽点)给 $A(i)\le A(v)$。这证明 (1) 第一行。

要得 (2)，在每个 $y$ 上取上述同一根坐标的外向路 $P_y$，长度 $D|y|$。对沿途各步用 (4) 与 Cauchy，
$$
             \frac{G(y)^2}{|y|^2 A(y)}
                       \lesssim \frac1{|y|}\sum_{e\in P_y} b_e(o).
$$
每条键只从同一条坐标线上的点收到权重，且这些点到原点的最大模均与该键所在半径同阶，所以总重有界。常数在所给紧区间上一致。用平移及格轴对称把各键移到一条固定键，再用[单源温度积分 (3)](../../../ising-to-o-n/work/xy-threshold/profile.md#单位源和温度预算)即得 (2)。例如若在一个非零长度的闭子区间上几乎处处有 $A(x)=o(|x|G(x)^2)$，则 (2) 除以 $\log R$ 后用 Fatou 就矛盾。

## 一组位置可变的单荷系数

以下把[固定单荷模板的全变差比较 (3)–(4)](../../../ising-to-o-n/work/xy-threshold/marked.md#只用一个近邻增量)用到直径可增长的模板。记 $c_s(P)=\langle\cos(P\cdot\theta)\rangle_s$。对任意固定 $k$，存在有限 $D_k$，使所有支撑于 $Q_{2R}$、总荷一且 $\sum |P_i|\le k$ 的整数表都满足
$$
       \boxed{\quad
        \left|\log\frac{c_h(P)}{M(h)\,a_P}\right|
                    \lesssim_{\beta,k} R^{D_k} M(h).
        \quad}                                                     \tag{5}
$$
这里 $0<h\le1$，常数对位置一致。

为证 (5)，写 $P$ 为一枚单位正荷与至多 $k$ 枚偶极之和。每枚偶极的矩由 Ginibre 及零场粗下界至少为 $c_\beta R^{-2}$。对单位正荷再逐枚加偶极，用[双副本乘积下界](../../../ising-to-o-n/work/infrared/charged.md#证明)
$$
             c_s(L+U)c_s(L-U)\ge c_s(L)^2 c_s(U)^2 .
$$
当 $L$ 为总荷一且 $U$ 是偶极时，对另一个因子 $c_s(L-U)$ 用[带场矩展开 (2)](../../../ising-to-o-n/work/xy-cft/amplitude/source.md#把二荷窗的矩带入正场)的 $C_k M(s)$ 上界。故一致有
$$
 c_\beta R^{-C_k} M(s)\lesssim_k c_s(P)\le C_k M(s).
$$
这里每次只按偶极个数递推。总荷二的有界腿数模板同样有 $c_s(V)\le C_k M(s)^2$。

现在把每个偶极沿格点路搭起，得到从单位正荷到 $P$ 的至多 $C_k R$ 次近邻改动，所有中间模板腿数有界。相邻的 $P',P''$ 在任意 $s\ge t>0$ 满足
$$
 |c_s(P')c_t(P'')-c_t(P')c_s(P'')|^2
 \le [F(s)-F(t)]\,[c_s(P'+P'')-c_t(P'+P'')],
$$
其中 $F(s)=\langle\cos(\theta_o-\theta_{e_1})\rangle_s$。在 $s/2\le t\le s$ 取两乘积的对数差，代价至多是绝对差除以 $c_{\beta,k} R^{-C_k}M(s)^2$，用 $M(s/2)\ge M(s)/2$。从 $h$ 到零按二分点相加后，Cauchy 给每次近邻改动的对数比变化至多
$$
 C_{\beta,k} R^{C_k}
 \left(\sum_{j\ge0}
           \frac{F(2^{-j}h)-F(0)}{M(2^{-j}h)^4}\right)^{1/2}
 \sqrt{c_h(P'+P'')}.
$$
第一因子括号对任意起始 $h\le1$ 一致有界，由[场增量可和性](../../../ising-to-o-n/work/xy-threshold/donor.md#倒数和转为场强可和性)和 $M(s/2)\ge M(s)/2$。平方根至多 $C_k M(h)$。最后沿格点路望远镜，零场比值按固定 $P$ 取极限，得到 (5)。

在 $\beta=\beta_\chi$ 改按磁化值二分，每段取 $M(t)=M(s)/2$。由[正场二荷相对幂降](../../../ising-to-o-n/work/xy-cft/amplitude/source.md#结论)与[横向核随场下降](../../../ising-to-o-n/work/lee/response.md)，
$$
      F(s)-F(0)\le\langle\cos(\theta_o+\theta_{e_1})\rangle_s
                     \lesssim M(s)^{2+\eta}.
$$
此时每次近邻改动在一段上的对数比变化至多 $C_k R^{C_k} M(s)^{\eta/2}$，直接求几何级数即可。这给出端点的 (5)，右端 $M(h)$ 改为 $M(h)^{\eta/2}$。

## 逐方向的相对变化

固定 $|x|=R$，取 $P=2x-o$，用 (5) 和[磁化上界 (2)](../xy/endpoint.md#结论)。存在固定充分大的 $B$，使 $h=R^{-B}$ 对全部 $|v|\le2R$ 都有
$$
       \left|A(v)-\frac{c_h(2v-o)}{M(h)}\right|\le C_\beta R^{-10}.
$$
正场下两个有界局部插入的[分离解析图](../../../ising-to-o-n/work/ward/flux/chart.md#结论)可按[逐位置预算](../xy/direction.md#结论)的同一正场版本使用。于是对每根格轴，从 $x$ 沿该坐标绝对值增加的方向移动 $0\le j\le cR$ 步，$A$ 的格点值可用次数 $O_\beta(\log R)$ 的单变量多项式逼近，绝对误差 $O_\beta(R^{-10})$。只需对 $c_h$ 取足够大的对数阶，使逼近误差吸收 $1/M(h)\le C_\beta R^B$，站点的两个局部插入分别为 $\cos 2\theta,\sin 2\theta$ 与 $\cos\theta,\sin\theta$。

沿此段 $A$ 的最大值为 $A(x)$。由一元 Markov 不等式，实区间上的多项式上确界至多为格点上确界的两倍，因为区间长度是次数平方的任意大倍数。再用一次 Markov 得首步变化至多
$$
          C_\beta \frac{\log^2(2R)}R A(x)+C_\beta R^{-10}.
$$
由 $A(x)\ge G(x)^2\gtrsim R^{-4}$ 可吸收误差，端点也成立。这里直接在上述双副本乘积下界中取 $L=x$ 和 $U=x-o$，使另一荷表为 $o$，除以 $M$ 并送场到零即可。向内走时从较内点反用此式。沿坐标路累加对数差，途中最大模始终在 $[3R/4,5R/4]$，得到 (1) 第二行。
