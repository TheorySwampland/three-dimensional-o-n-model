# 薄层外一枚真二荷的局部压强曲线分辨全部磁场聚点

**原格推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 的零场自由态。使用[任意尺度的两荷增长](meeting.md#下游)及[真二荷的内在性](../drift/intrinsic.md)。不假设磁场全列收敛、伸缩协变或反演律。以下压强是两份**有限支撑扰动**的对数配分增量之差。齐次场单位体积压强的单独分辨性未在此证明。

## 可以固定的试验

写 $z_j=e^{i\theta_j}=X_j+iY_j$，$g_R=\langle z_0\bar z_{Re_1}\rangle$，$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$，$a_R=\sqrt{g_R}$，$\Gamma_R=R^3b_R$。取整数 $R\to\infty$，在实际轴值单位上取磁场和真二荷
$$
   \Phi_R(f)=\frac1{R^3 a_R}\sum_x f(x/R)z_x,\qquad
     U_R(f)=\frac1{\Gamma_R}\sum_x f(x/R)z_x^2 .
$$
磁场律聚点的紧空间记为 $\mathcal K$，每个 $P\in\mathcal K$ 有唯一的联合极限，记为 $(\Phi,U)$，下标 $P$ 表期望或取相应核。依据见下节。

预定任意 $0<\varepsilon<1/4$，横向任一开圆盘 $V$ 半径小于一。只用以下一套表。

* 令 $q_m=1+\varepsilon/(m+1)$，$m=1,2,\ldots$。每张图上的磁探针只放在格层 $x_1=\lfloor q_mR\rfloor$，横向坐标除以 $R$ 落在 $V$。各格距的不同层数至多 $\varepsilon R+2$，实际按此选法至多 $C\sqrt R$。在 $m\le\sqrt R$ 时直接数层，其后只剩宽度 $C\sqrt R$ 的区间。
* 在每层选可数个非负实光滑横向测试，支在 $V$ 内，模至多一，其实线性张成在 $C_c(V)$ 中对固定紧支测试一致稠密。选两条线性无关的单位向量 $\mathbf v_1,\mathbf v_2$，可取 $\mathbf v_1=(1,0)$，$\mathbf v_2=(\cos\vartheta,\sin\vartheta)$，$0<\vartheta<\pi/4$。将层、测试和方向的所有组合排为一列，第一项取非零测试和 $\mathbf v_1$。记
$$
       B_{j,R}=\frac1{R^2 a_R}\sum_{y\in\mathbb Z^2}
              f_j(y/R)\,\mathbf v_{\ell_j}\cdot
                  s_{(\lfloor q_{m_j} R\rfloor,y)} .
$$
* 固定严格递增、在有理数域上线性无关的正数 $\lambda_j\in(j,j+1/2)$。逐次避开前面有限组数的有理线性张成即可。置
$$
           H_R(t)=\sum_{j\ge1}2^{-j}e^{-\lambda_j t}B_{j,R}
                         \qquad (t>0).
$$
  各格距可只留前 $J(R)$ 项，$J(R)\to\infty$ 的速度任意。以下均用固定原点作局部读数，$\omega\in(0,1)$ 固定，
$$
      D_R(t)=\log\langle(1+\omega\cos2\theta_0)e^{H_R(t)}\rangle
                       -\log\langle e^{H_R(t)}\rangle .              \tag{1}
$$
  因 $\langle1+\omega\cos2\theta_0\rangle=1$，这是原点的参考密度乘 $1+\omega\cos2\theta_0$ 前后，同一磁场表的压强差。也可直接用 $(e^{D_R(t)}-1)/\omega$，即带场时实二荷的均值。

存在充分大的固定 $t_0>0$，使 $D_R(t_0)\asymp b_R$。若 $\Phi_R$ 趋于 $P$，则有实解析函数 $\mathcal C_P$ 使
$$
   \boxed{\qquad
       \frac{D_R(t)}{D_R(t_0)}\longrightarrow\mathcal C_P(t)
          \quad(t>0),\qquad
       \mathcal C_P=\mathcal C_{P'}\ \Longleftrightarrow\ P=P'.
   \qquad}                                                         \tag{2}
$$
收敛在正实紧段上连同各阶导数成立。$P\mapsto\mathcal C_P$ 为到其像的同胚。对任意两份不同的磁场，曲线只在充分大的 $t$ 上看就有严格的固定顺序。因而只需比较任意一个给定的趋于正无穷的实数列上的值。检验本身只用磁场轴单位，真二荷的未知振幅已相消。

## 联合场和远处的单点

由[超三半增长与真二荷增长](meeting.md)有固定 $1<p<3/2$，
$$
        g_l/g_R+b_l/b_R\lesssim(R/l)^p\qquad(1\le l\le R).
$$
另有 $g_R/g_l\lesssim l/R$ 和
$$
    d_R/d_l\lesssim(l/R)^\alpha,\qquad d_R=b_R/g_R,\qquad \alpha>0
                                                                    \tag{3}
$$
由[普通历史与无高斯判据](../pole/history.md#结论)。[联合紧性和分离收敛](../companion.md#去掉碰撞带)及[真实二荷的内在性](../drift/intrinsic.md)于是适用于每个格距序列。任意整数母尺度的说明见[齐次正场的全尺度极限](../operator/field.md)。具体地，所用格点历史对所有整数统一，内在性证明的固定二进内倍率均可取最近格点半径，分离位置的取整误差趋零。故同一磁场律不能配上两个不同的真二荷联合律。分离核在互异位置局部一致收敛且实解析，全部混合矩无接触项。在任意原列再取聚点即知联合律及这些分离核随 $P$ 连续。

磁场在每张格层上使用[直接取迹 (5)](../normalization.md#由格点直接取低维磁迹)的均方逼近。这里原文 (6) 可直接取指数 $p<3/2$，分离二点用相应子列极限。因此有限组 $B_{j,R}$ 均有相应的连续场磁迹极限 $B_j$。复 Wick 及二维上的 $p<2$ 给
$$
        \| B_{j,R}\|_k\lesssim \sqrt k \qquad (k\ge2)
$$
常数对全部 $j,R$ 一致。$\Phi,U$ 用复数表示，$\bar\Phi,\bar U$ 为其共轭。

原点的 $U(0)$ 只在与远处磁词的配对中读取。令 $T$ 是仅用 $x_1\ge 3R/4$ 处磁腿的任一平方可积读数，对 $x_1=\lfloor R/2\rfloor$ 作反射 Cauchy，得到
$$
       b_R^{-1}|\langle z_0^2 T\rangle|
             \le \frac{b_{2\lfloor R/2\rfloor}}{b_R}\,\|T\|_2
             \lesssim \|T\|_2 .                                     \tag{4}
$$
$\bar z_0^2$ 同样成立。故在含一枚原点真二荷、有限多枚远磁迹的读数中，可先将磁迹改为厚度趋零的平滑体测试，误差由均方逼近和一致高矩控制。对固定平滑体测试，去掉其它位置的碰撞带也可用 (4)。具体地，对有一对磁腿接近的磁词部分，取其普通 $L^2$ 范数，复 Wick 上界中每个位置只在一条边上，边上的距离负幂 $p<3$ 在体积上可积，故这些配对积在短带上的质量一致趋零。对平面腿亦可直接使用横向距离负幂 $p<2$。于是带原点 $U$ 的配对收敛且只由联合律决定。这里没有把 $U(0)$ 当成有有限方差的随机变量。

写 $H(t)=\sum_j 2^{-j}e^{-\lambda_j t}B_j$，并定义
$$
       R_P(t)=
         \frac{\langle \operatorname{Re} U(0)e^{H(t)}\rangle_P}
                       {\langle e^{H(t)}\rangle_P}.
$$
分子按 (4) 和级数读取。对任意固定的有界系数和，磁指数矩在固定复紧集上有统一上界。用上面的 $\sqrt k$ 矩界展开，再用 (4) 控制真二荷项，即可先对有限个测试取极限，再去掉级数截断。由 $\sum 2^{-j}<\infty$，取 $J(R)\to\infty$ 也给相同结果。实参数时分母至少为一，故每个正实紧段都有公共的复邻域使分母一致离开零。因 $b_R\to0$，沿同一列有 $D_R(t)/(\omega b_R)\to R_P(t)$，并有各阶导数的收敛。

## 一维参数上的系数

对充分大的 $t$，有绝对收敛的展开
$$
 R_P(t)=
  \sum_{\boldsymbol n}
       e^{-t\sum_j n_j\lambda_j}
       \left(\prod_j\frac{2^{-jn_j}}{n_j!}\right)
       \kappa_P\big(\operatorname{Re} U(0);
                       B_1^{[n_1]},B_2^{[n_2]},\ldots\big).        \tag{5}
$$
$\boldsymbol n$ 遍历非负整数且有限支撑的表，$B_j^{[n_j]}$ 表 $n_j$ 枚独立标签，$\kappa$ 是联合累积量。直接以幂级数展开分子及分母的倒数即得。绝对收敛来自上述矩界与 (4)，可先取 $t$ 大到分母的非常数项绝对和小于 $1/2$。荷守恒令最低可能项为两枚磁腿。实际首项为
$$
       \tfrac18 e^{-2\lambda_1 t}
                \langle \operatorname{Re} U(0) B_1^2\rangle_P .
$$
系数一致为正。在第一测试内取两座互离小片，分离三点由[合格壳的下界 (1)](../../embedding/association/harmonic-bridge.md#结论)取得统一正底，其余项非负。余项由统一绝对收敛且下一指数严格更大而一致低阶。故可固定 $t_0$，有 $R_P(t_0)\asymp1$ 于全部 $P$。由紧性，$D_R(t_0)\asymp b_R$ 对充分大的 $R$ 成立，(2) 中的极限为 $R_P(t)/R_P(t_0)$。

(5) 的每个指数只来自一个多重下标，且任一有界区间内的指数仅有限个。故若两份归一曲线的系数有差别，取首个不同系数，充分大的 $t$ 上两者的差严格同号。若没有差别，就得到所有带一枚 $\operatorname{Re} U(0)$ 的磁累积量相等，双方各除以自己的 $R_P(t_0)$。

先按方向取实线性组合，再复线性延拓，可在各枚磁腿上分别用 $\Phi$ 或 $\bar\Phi$。在横向互异的指定位置，用各层中测试的稠密性逼近小支撑光滑测试，再缩到点。由分离核连续性，得到各点累积量。每个法向坐标可在 $\{q_m\}$ 上独立取值，积聚点 $1$ 仍在分离开集内。逐个法向坐标应用一元实解析唯一性，再用三维互异构形空间连通性，延拓至所有磁腿互异且均非零的构形。磁标签总荷为 $-2$ 时 $\operatorname{Re}U=(U+\bar U)/2$ 仅第一项有贡献。于是已知
$$
          \frac{\kappa_P(U(0), Z_1,\ldots,Z_j)}{R_P(t_0)}
                                                                    \tag{6}
$$
在全部这类互离的磁词上，$Z_i$ 表一枚指定符号的点磁腿。

## 把二荷降成一个普通标签

取互离的点磁词 $Z_1,\ldots,Z_k$，均在 $x_1>2$ 内，总荷为 $-1$。令 $y=\delta e_2$，$0<\delta<1/4$。有
$$
 \boxed{\quad
   \kappa_P\big(\Phi(0),Z_1,\ldots,Z_k\big)
      =\lim_{\delta\downarrow0}
       \frac{\kappa_P\big(U(0),\bar\Phi(y),Z_1,\ldots,Z_k\big)}
            {\kappa_P\big(U(0),\bar\Phi(y),\bar\Phi(e_1)\big)} .
 \quad}                                                             \tag{7}
$$
分子和分母可用 (6)，共同的标量相消。这一步无需知道外部平台的压强绝对值。

具体地，取 $l=\lfloor\delta R\rfloor$，令 $A(le_2)$ 为[普通无限臂的一访](../drift/cone.md)。按[真格点二荷相对降阶 (4)](../pole/lower.md#真格点二荷的相对降阶)，在距原点约 $R/2$ 的第一坐标镜面的反射范数中，
$$
   \left\|\frac{z_0^2\bar z_{le_2}}{a_R A(le_2)}-\frac{z_0}{a_R}\right\|_{\rm ref}
                        \lesssim d_R/d_l\lesssim\delta^\alpha .
$$
该处的格点证明只用普通超一次增长，不需在全列取幂律。外侧任一固定子词用磁单位后反射范数有界，由 Wick 及分离几何。单独的 $e_1$ 腿也在外侧。故包含这两枚相邻标签的每个矩，除以 $A(le_2)/b_R$ 后，与把它们合成一枚 $\Phi(0)$ 的矩之差至多 $C\delta^\alpha+o_R(1)$。而
$$
              A(le_2)/b_R\asymp b_l/b_R
                    \gtrsim \delta^{-1-\alpha}
$$
由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)、(3) 与 $g_l/g_R\gtrsim R/l$。分母合并后的普通矩在极限中为一，因采用单位轴距归一。

将联合累积量按集合分拆展开。两枚相邻标签同块的分拆与合并标签以后的分拆一一对应，系数相同。不同块的各个因子只有固定间隔的腿，合计一致有界，除以 $A(le_2)/b_R$ 后消失。三枚腿的分母无低阶分拆贡献。先送 $R$，再送 $\delta$，得到 (7)。证明没有交换两个未控制的碰撞极限，也没有要求 $A(le_2)/b_R$ 本身沿原列收敛。

因此全部中性磁累积量在一个非空分离开集上恢复。用实解析延拓、平移和荷守恒，得到任意分离磁矩。由无接触项及普通 Wick 的矩确定性得到整份磁场律。证明 (2) 的单射。前述联合紧性也给曲线依场律连续，紧空间到 Hausdorff 空间的连续单射在像上有连续逆。

## 范围

(7) 使用真实二荷**在局部磁扰动下**的响应。在 (1) 中，一枚局部密度扰动搭配同一套磁窗表就足够。只比较真二荷的轴上二点、齐次正场状态方程或不带局部扰动的单个平面，本页没有证明类似结论。也没有证明 (2) 的曲线在所有格距上具有唯一极限。
