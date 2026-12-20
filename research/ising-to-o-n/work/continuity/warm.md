# 三维有序相的正场刚度与位移律

固定三维最近邻单位球面模型，整数 $2\le N<\infty$，$\beta>0$，要求此温度的最大体磁化 $m>0$。取相互垂直的单位轴 $X,Y$，在作用中加 $h\sum_i X_i$，$X_i=X\cdot s_i$。$h>0$ 时取[正场自由穷竭态](../ising-ii/positive.md) $\nu_h$，也是[唯一平移不变正场态](face.md)。记 $\nu_0=\lim_{h\downarrow0}\nu_h$，为磁化 $mX$ 的纯态。写
$$
 K_h(x)=\nu_h(Y_0 Y_x),\quad M(h)=\nu_h X_0,\quad
 \rho(h)=\frac{h^2}2\sum_x x_1^2 K_h(x) .
$$
用 $A$ 表示[零场横向振幅](transverse.md)，归一化为 $A/(4\pi|x|)$。令 $\rho=m^2/A$，为[严格零场刚度](stiffness.md)。以下为研究证明，待复核。

**定理。** 对每个这样的 $N,\beta$，
$$
 \boxed{\quad
     \lim_{h\downarrow0}\rho(h)=\rho,\qquad
     \frac h{M(h)}\sum_x K_h(x)\delta_{\sqrt h x}
      \ \Longrightarrow\ \mathcal Y,\quad
     \widehat{\mathcal Y}(p)=\frac1{1+(\rho/m)|p|^2}.
 \quad}                                                            \tag{1}
$$
收敛包含所有混合矩。例如对整数 $k\ge1$，左侧概率律的第一坐标 $2k$ 阶矩趋于 $(2k)!(\rho/m)^k$。取 $h=R^{-2}$，这给出 $R^{-5/2}$ 磁窗的横向协方差 $m(-(\rho/m)\Delta+1)^{-1}$。这里不要求一般分量数的 $K_h(x)$ 关于 $h$ 逐点单调。

## 正场的二阶矩上界

有 $M(h)\ge m$，由体压强的凸性及正场极限。由[加权旋转](../ising-ii/positive.md#加权旋转)，
$$
          K_h\ge0,\qquad h\sum_x K_h(x)=M(h).
$$
固定 $h>0$ 时有指数尾。取 $X,Y$ 平面的角流 $j$ 和[相位曲率](ordered-current.md) $\mathcal K_h$，接触项用此时的 $\nu_h$。与零场相同，固定其余坐标后的角度展开给 $0\preceq\mathcal K_h\preceq\beta I$。角流二点可和，因为按未含 $Y$ 的投影条件化，每个乘积项只剩两枚 $Y$ 和模至多一的系数，故绝对值由常数乘相应 $K_h$ 控制。于是其 Fourier 变换连续。

对紧支撑角 $g$ 作格点换元，给边加梯度角等价于把场转过各点的 $g_i$ 或 $-g_i$。在零角处对共同倍数取两次导数，得到
$$
       (\nabla g,\mathcal K_h\nabla g)
        = h M(h)\sum_i g_i^2-h^2(g,K_h g).
$$
这也可先在有限自由盒作变换再取极限。取第一轴频率 $t$，
$$
      4\sin^2(t/2)\widehat{\mathcal K}_{h,11}(t,0,0)
          =h^2\sum_x(1-\cos(t x_1))K_h(x).
$$
故 $\widehat{\mathcal K}_{h,11}(0)=\rho(h)\le\beta$。再按[横向频率单调性](../infrared/decay.md#一条直线足够)，
$$
      \rho(h)\le\widehat{\mathcal K}_{h,11}(0,t,0).
$$
第一方向实流在第二方向的空间反射下是偶的，故此处用的是频率单调性。也可直接把可和的实流二点在其它两方向求和，各层和由反射正性非负，零频取到最大。按[角流的空间正则性](../infrared/stiffness.md#两端紧性) (3)–(4)，非零小频率的右端在 $h\downarrow0$ 时趋于对应零场值。所需的反射由正场对称穷竭得到，二阶算子界与 $h$ 无关，局部收敛定出分布极限。于是先送 $h\downarrow0$ 再送 $t\to0$ 得
$$
                      \limsup_{h\downarrow0}\rho(h)\le\rho .         \tag{2}
$$

## 足够快的位移尾

对 $0<h\le1,\ r\ge1$ 有
$$
      h^2\sum_{|x|_\infty\ge r}|x|_\infty^2 K_h(x)
             \le C\exp[-c\log^2(2+\sqrt h\,r)].                     \tag{3}
$$
这是[位移尾递推](displacement.md)在一般球面上的版本。下面说明各项输入，尤其保留递推所需的二次幂。

* 将 $X,Y$ 旋转 $45$ 度，用[带标记角度输运](scalar-variance/transport.md)的 $U,t,a_i,b_i,\sigma_i,\tau_i$。两色的场分量均为 $h/\sqrt2$，两轴磁化至少 $m/\sqrt2$。冻结 $U,t$ 后的两套正边界选择、符号协方差按环境平均的拉伸指数尾，分别由[冻结投影](scalar-variance/projection.md)和[正场补充](scalar-variance/field.md#一致的符号截断二点)给出。确实替换一套符号时其它所有分量均值保持不变，由正场平移不变唯一性取等。周期位移允许同一正场，小振幅的单点估计用球面的一轴投影。其余鬼点与正钉扎计算全在 Ising 符号上。
* [真自旋预测](predict-ward.md)的 (1)、(5) 已对球面成立。这和上面 $h^2\sum |x|_\infty^2 K_h\le6\beta$ 给出递推初值。各截面的真实预测是内区条件积分，仍只读一层。转角求导的单点邻边得分由 $6\beta$ 控制，冻结投影后旋转速度至多一。
* 终点权 $0\le f\le1$ 的输运速度是 $w_i=M_i[\ell f]N_i$，$\ell=h/\sqrt2$，取所引输运文的符号均值记号。即使平面半径很小，仍有
$$
      \mathbb E w_i^2\le C\mathbb E[a_i M_i[\ell f]]
                  = C\,\frac h{\sqrt2}\sum_j f_j K_h(i-j).          \tag{4}
$$
因为 $0\le M_i[\ell f]\le M_i\le(6\beta+1)a_i$，最后一个界来自该点给定全部邻号后的双曲正切。这样直接估计速度的平方即可，无需把变半径版本的一阶矩除以半径。对有限自由盒的局部角函数用输运 (3) 和 (4)，再取局部极限及关于 $U,t$ 的条件均值保留平方界。极限的角坐标几乎处处有定义，因单点半径为零的概率为零。
* 在[多尺度截面计算](scalar-variance/mass.md#二速度与截面导数)中，$\lambda_t$ 现在条件于 $U,t$。角导数的两项仍是局部得分的条件协方差和真自旋预测导数，有限正边界逼近中的导数尾仍可和。因速度在距源 $r/40$ 以外的二阶均值用 (4) 给出 $C B(s/D)/s^2$，$s=\sqrt h\,r$，故[同一个截面配两个源](displacement.md#同一个截面配两个源) (3) 两式保持不变。这里 $B(s)$ 仍是该文的位移尾与单位半径预测方差的共用上界。截面只用几何，常数可依赖 $N,\beta,m$。于是 $B(s)\le s^{-1/2}B(s/D)+C e^{-c\log^2s}$，迭代给出 (3)。

## 把均匀场换成可和的远端

令 $h=R^{-2}$，$R\to\infty$ 可取任意正实数。对任意非负紧支光滑 $f$，$f_i=f(i/R)$，将证
$$
    \limsup_{R\to\infty} R^{-5}\sum_{i,j} f_i K_h(i-j) f_j
                       \le A(f,(-\Delta)^{-1} f).                   \tag{5}
$$
$N=2$ 可用[正场响应](../lee/response.md#正场与分离源)将 $K_h$ 逐项放大到 $K_0$ 即得。以下取 $N\ge3$。固定 $L$ 充分大使支撑落在 $Q_{L/2}$，置
$$
     w(y)=\min(1,(L/|y|_\infty)^4),\quad w_i=w(i/R),\qquad
     P_R(t)=R^{-1}\log\nu_h\exp(t h\sum_i f_i Y_i),
$$
其中 $w(0)=1$。令 $P_{R,L}(t)$ 为同一压强增量，将 $\nu_h$ 换为
$$
 \frac{\exp(h\sum_i w_i X_i)}{\nu_0\exp(h\sum_i w_i X_i)}\,\nu_0 .
$$
固定 $R,L$ 时权的指数绝对可和。对实 $t$ 有
$$
     |P_R(t)-P_{R,L}(t)|\le C_f |t|\,\eta(L),\qquad
                                    \lim_{L\to\infty}\eta(L)=0,      \tag{6}
$$
对 $R\ge1$ 一致。

事实上用[同一探针比较 (5)](probe-field.md)于 $a_i=h,\ b_i=h w_i+\delta$，探针表取 $h f_i$。先固定 $0<\delta<h$ 取自由穷竭，再送 $\delta\downarrow0$。第二组场可以看成 $\nu_\delta$ 加可和权，故有上述极限。右端的 $(b_j-a_j)^2/b_j$ 在极限为 $h(1-w_j)^2/w_j$，用 $4h/w_j$ 支配，固定 $h$ 时乘核的指数尾可求和。于是
$$
  |P_R(t)-P_{R,L}(t)|
  \le |t|\frac{h\sum_i f_i}{R}
       \left(\sup_{i:f_i>0}h\sum_{|j|_\infty>LR}
                    (|j|_\infty/(LR))^4 K_h(j-i)\right)^{1/2}.
$$
$h\sum f_i=O_f(R)$，括号内由 (3) 趋零。这里仅需要 $\sqrt h\,x$ 的某个大于三的统一阶矩，将 $w$ 的幂相应选取即可。

## 可和场的压强代价

对任意固定 $q>0$，
$$
      \lim_{R\to\infty} R^{-1}\log\nu_0
                  \exp(q h\sum_i w_i(X_i-m))=0 .                     \tag{7}
$$
下界用 Jensen。上界先截断到固定物理盒，再将权用非负阶梯函数逼近，两种误差按 $R^{-3}\sum_i|\Delta w_i|$ 控制。对每个固定小立方体上的常权项，在从零到 $q$ 的共同插值参数下，任意一列倾斜态按该小立方体的格点均匀平移后的局部聚点都是零场平移不变 Gibbs 态。因为格点边长趋于无穷，倾斜外场一致趋零。故平均 $X_i$ 的上极限不超过 $m$，对全部插值参数一致。用对数的导数积分即得 (7)。

将 $p>1,\ 1/p+1/q=1$ 用于 $P_{R,L}(t)$ 的分子。纵场减去 $m$，分母由 Jensen 至少为一。由 (7) 和[非负横向窗的次高斯界](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)，得
$$
  \limsup_R P_{R,L}(t)
   \le \limsup_R \frac1{p R}\log\nu_0\exp(p t h\sum_i f_i Y_i)
   \le \frac{p t^2}2 A(f,(-\Delta)^{-1} f).
$$
次高斯界可先在正场有限图中用，再取自由穷竭和零场极限，固定 $R$ 时探针只读有限个点。也可由[探针文 (3)](probe-field.md#二同时加探针)对参数积分。这里用的是 $f\ge0$。送 $p\downarrow1$，再以 (6) 送 $L\to\infty$。

在 $t=0$ 的一个固定复邻域，$P_R$ 的零值对数分支解析且局部一致有界。确实按[球面锥管](cone-source.md)只需 $|\Im t|\|f\|_\infty<1$，从有限图取极限时用 Hurwitz。实部至多 $|t|h\sum_i f_i/R$，用圆盘的实部估计即可。于是任意子列可再取解析收敛子列。极限在实轴上具有刚得的二次上界，且在零点函数值和一次导数都是零。取二次导数即得 (5)。使用 (6) 的顺序避免了把一阶误差形式微分两次。

## 谱的两个矩

记 (1) 左边的概率律为 $\mathcal Y_h$。其第一坐标二阶矩为 $2\rho(h)/M(h)$，所以紧。任取弱聚点 $\mathcal Y$。按[最大相关](maximal.md)有 $K_h(x)\le C/(1+|x|)$，因为正场态纯、对称且反射正。故 $m\,\mathcal Y$ 具有 $C/|x|$ 控制的密度，无接触项，由[中心化二点的空间旋转](covariance.md)可知它旋转不变。

沿第一坐标把 $K_h$ 在另两坐标求和。由整面和半整面反射正性，此非负可和序列在 $n\ge0$ 有形式 $\int_{[0,1)} u^n\,d\lambda_h(u)$。确实可以用横向大盒和除以面积后取极限，两种 Hankel 矩阵皆半正定，矩序列有界，可和性排除 $u=1$。于是按归一权
$$
      \frac{h}{M(h)}\frac{1+u}{1-u}\,d\lambda_h(u)
$$
取 $\ell=h u/(1-u)^2$ 的分布 $\pi_h$，有
$$
   \widehat{\mathcal Y}_h(t,0,0)
     =\int\frac{d\pi_h(\ell)}
                 {1+\ell\,4\sin^2(\sqrt h\,t/2)/h},\qquad
              \int\ell\,d\pi_h=\rho(h)/M(h).
$$
用 (2) 再取弱极限 $\pi$，得
$$
   \widehat{\mathcal Y}(p)=\int\frac{d\pi(\ell)}{1+\ell|p|^2},
                   \qquad \int \ell\,d\pi\le \rho/m .
$$
无接触项排除 $\pi\{0\}>0$。对 $\ell>0$ 的混合核可用三维 Yukawa 密度 $e^{-|x|/\sqrt\ell}/(4\pi\ell|x|)$，由径向积分直接验证 Fourier 变换。

(5) 传到极限即 $m(f,\mathcal Y*f)\le A(f,(-\Delta)^{-1}f)$。这里固定光滑窗的格点自相关在位移变量上一致趋于连续自相关。取非零非负 $f$，对 $f(\cdot/\epsilon)$ 应用此式，除 $\epsilon^5$ 并令 $\epsilon\downarrow0$。核中指数变成 $e^{-\epsilon|x-y|/\sqrt\ell}$，用单调收敛得
$$
       m\int\ell^{-1}\,d\pi\le A .
$$
于是
$$
       1\le \int\ell\,d\pi\int\ell^{-1}\,d\pi
                        \le \rho A/m^2=1 .
$$
等号迫使 $\pi=\delta_{\rho/m}$，给出 (1) 的唯一可能极限。二阶矩由 (2) 和 Fatou 夹住，故 $\rho(h)\to\rho$。由 (3) 有全部固定阶矩的一致可积性，混合矩结论随之成立。

该论证比较的是固定有序温度的齐次正场与零场。它没有证明轴向最小指数衰减率在除以 $\sqrt h$ 后收敛，消失的谱重仍可能影响这个读数。
