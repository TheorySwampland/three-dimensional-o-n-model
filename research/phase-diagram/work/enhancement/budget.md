# 真实两平面温带的中性响应与空间位置

研究推导，待复核。取[两平面温带 (A)](interior.md#结论)及其几乎处处的真实零场极限。以下所有满测集可取同一个。对每个偶数 $k\ge2$，记
$$
      F(\mathbf x)=\prod_{j=1}^k X_{x_j},\quad
      d_i(\mathbf x)=\operatorname{Cov}(F(\mathbf x),a_i),
                   \qquad a_i=|P_i|^2,\qquad
      s_i=1+\min_j |i-x_j| .
$$
给定 $B\ge2$，$R\ge2$，要求 $R/B\le |x_l-x_j|\le BR$ 对 $l\ne j$ 成立。$|x|$ 取欧氏范数。记 $U_i$ 为[局部中性词](word.md#结论)在 $i$ 处的平移，即
$$
               f(a_{i+D})\cos(p\cdot\theta)\cos(b\cdot\phi),
       \qquad |f|\le1,\quad \sum p=\sum b=0
$$
两支荷支于 $i+D$，$D$ 固定。允许任意固定个数的线性组合。

## 结论

对每个固定 $A\ge 1$，写 $V=x_1+Q_{\lceil R^A\rceil}$，有
$$
 \boxed{\begin{aligned}
      \sum_{i\in V} \frac{|\operatorname{Cov}(F(\mathbf x),U_i)|}{E F(\mathbf x)}
                                &\le C\log^C(2R),\\
         \frac{|\operatorname{Cov}(F(\mathbf x),U_i)|}{E F(\mathbf x)}
                        &\le C\frac{\log^C(2R)}{s_i^3}
                                                    &&(i\in V).
 \end{aligned}}                                                       \tag{1}
$$
对 $k=2$，同样可取 $F=P_x\cdot P_y$。对一般 $k$，分子也可换成带相应半径的任一单独的 $\pm1$ 荷表的读数，但分母仍为原来的 $E F$。常数仅再读参数、$A,B,k$ 及局部词范围与荷数。若 $U$ 含被动角，任取相应周期局部聚点作协方差，上界相同。对 $f$ 为有界可测函数时仍成立。

特别地，对两枚分离宏观磁窗，以其普通二点量级作单位后，一处固定中性读数与外部磁腿的协方差至多为 $R^{-3}$ 乘对数幂。这里没有把有限枚磁腿的控制换成对全部球外自旋的最佳预测。这个区别在[标量阈值路线](../scalar/almost.md#一个投影必能由有限枚磁腿读到)中仍然重要。

## 固定位置积分

有界度数和参数范围内，
$$
     E F(\mathbf x)\asymp_k
             \sum_{\mathcal P}\prod_{\{l,j\}\in\mathcal P}
                                      G_q(x_l-x_j) ,                 \tag{2}
$$
其中 $\mathcal P$ 跑两两配对。下界将每对 $X$ 单项式用[活动块正关联](../anisotropy/replica.md#允许的读数)分开，每对期望为 $G_q/2$。上界用[最强平面的荷配对](../../../ising-to-o-n/work/phase-diagram/slot.md#二切平面与重复度)，或将 $X$ 逐个写成 $(P+\bar P)/2$ 后对每张荷表用同一个 permanent 上界。该估计允许被动块强度不超过活动块。故 $E F\ge c_{B,k} R^{-k}$，且每个位置平移 $O(R/\log^2 R)$ 对右端仅付固定倍数，见[位置比较 (2)、(4)](interior.md#空间位置)。

在任一内闭区间 $I\subset(0,q_*)$，有
$$
           \int_I\sum_i \frac{d_i(\mathbf x)}{E F(\mathbf x)}\,dq
                                  \le C_{I,k,B}\log(2R).           \tag{3}
$$
先在有限周期用[被动边比较 (2)](passive.md#不动活动平面的上尾比较)给
$\sum_i d_i\le C\partial_q E F$。所有项非负。除以 $E F$ 后积分。下端可再减到 $q=0$，此时原模型周期极限及 (2) 给对数界；上端期望至多一。用[活动自旋局部极限](interior.md#空间位置)及 Fatou 得 (3)。对 $F=P_x\cdot P_y$ 直接用 $G_q$，或在 $X_xX_y$ 中保留该余弦项。

固定 $B,k$，取二进 $R$，将各 $x_j$ 独立地限制在 $Q_{\lceil 4BR\rceil}$，将分离下界放宽为 $R/(4B)$。按 (3) 求和、Markov 及二进可和性知，对几乎每个 $q$，
$$
           \sum_{\mathbf x}\sum_i
                  \frac{d_i(\mathbf x)}{E F(\mathbf x)}
                          \le C_{q,B,k} R^{3k}\log^3(2R) .          \tag{4}
$$
按平移不变性和调大 $B$，下文可令待估点列的 $x_1=0$ 且只用这些二进尺度。

## 同时移动有限枚磁腿

用[分离解析图 (1)](../../../ising-to-o-n/work/ward/flux/chart.md#结论)的有界插入版本。这里只取上确界乘积，故整组平移的正压缩证明不涉及 Wick 或角的类型，只用平移、立方群和各个坐标及面对角反射。[活动律的极限](interior.md#空间位置)满足这些条件。更具体地，在任一法向用反射空间中完整的板作端向量，范数不超过相应有界读数的模上界，中间间隙用正转移谱幂；面对角方向的一整步可以用相邻两个过点平面的复合表示，奇半步留在端向量内。其余的格点插值只用这组有界解析盘。

取 $L=\lfloor c R/\log^2(2R)\rfloor$。对固定的 $\mathbf x$ 及每一个 $i\in V$ 取一个最近的 $x_j$，令
$$
               x_l'=x_l+w_l,\qquad i'=i+w_j,
$$
各个 $w_l$ 独立走上面的半径 $L$ 立方体。若 $|i-x_j|\le c_0 R$，$c_0$ 只读 $B,k$ 且足够小，就把这两处合成一个有界插入，其余磁点仍互离。否则把 $i$ 当成单独一个插入。对乘积期望和期望的乘积都可用所引解析图，故 $d_{i'}(\mathbf x')$ 在这些位移上由次数 $C_D\log(2R)$ 的多项式以误差 $R^{-D}$ 一致逼近，$D$ 可任意大。这里把 $i$ 与第 $j$ 腿用同一个位移，不增加次数。

因数据非负，用[非负插值 (3)](../xy/direction.md#在多项式小的量级上插值)的 $3k$ 维版本，以位移平均乘 $C_D\log^{6k}(2R)$ 加 $O(R^{-D})$ 上估中心值。其证明把最大模点周围半径 $c L/\log^2 R$ 的格盒与位移域取交，体积比例改为对数的 $-6k$ 次。对 $i$ 求和时，每个 $i'$ 至多由 $k$ 个 $i$ 得到。再用 (2) 比较移动前后的分母，用 (4) 求和，有
$$
                  \sum_{i\in V} d_i(\mathbf x)
                    \le C\log^C(2R)\, E F(\mathbf x).                \tag{5}
$$
误差取 $D>10+3A+k$ 即可。

对单个 $i$，若 $s_i\ge C_D\log^2(2R)$，只移动这处半径测试，使用半径 $c s_i$ 的立方体。如果 $s_i$ 远大于 $R$，先把全体磁点合为一个有界插入；其余情形的最小间距为 $s_i$ 的固定正倍。按同样的非负插值，用 (5) 在稍大区域求和，得到
$$
                    d_i(\mathbf x)\le
             C \frac{\log^C(2R)}{s_i^3}\, E F(\mathbf x).
$$
更小的 $s_i$ 用 (5) 本身。这里对数常数容许依赖 $A,B,k$。

## 换回一般中性测试

将 $F$ 写成至多 $2^k$ 个非负系数的活动余弦词。每个词对 $a_i$ 的协方差非负，故不超过 $2^k d_i$。按[局部中性词证明的末段](word.md#对次数求和)，截断在 $\lceil C_D\log(2R)\rceil$ 次，各自对 $U_i$ 的协方差绝对值至多
$$
                      C\log^C(2R)d_i + C R^{-D}.
$$
先在有限周期使用，再送任一局部聚点。若 $f$ 仅有界可测，在固定局部窗上先按独立均匀平方先验作 $L^1$ 逼近，模上界保持。局部密度一致有界，故此逼近一致有效。角不连续处只是各个半径端点，亦为零测。放大 $D$ 即得 (1)。作满测集时可取可数个整数 $A,B,k$，中性词本身不引入额外例外集。
