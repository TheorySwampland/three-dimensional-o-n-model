# 齐次纵场中的角流谱与逐层消元

**条件定理，研究推导待复核。** 三维最近邻 XY，$\beta_\chi$，齐次纵场 $h\ge0$ 下取全格自由极限。$K_h$ 表真实横向二点，$M(h)$ 表磁化。以 $L_h$ 表普通边的相位 Hessian，即含场整数净流的协方差，
$$
        L_h(e,f)=\beta_\chi E_h(s_x\cdot s_y)\mathbf1_{e=f}
                      -E_h(j_e j_f),\qquad
        j_e=\beta_\chi\sin(\theta_y-\theta_x),\quad e=(x,y).
$$
用边中点 Fourier 约定，$d_j=2\sin(k_j/2)$，$\Pi$ 是 $d^\perp$ 投影。设有[标准柱曲率界](../../os/vector/twist.md)。则对所有场强 $h\ge0$，有统一常数
$$
        |L_h(e,f)|\le\frac{C}{(1+\operatorname{dist}(e,f))^4},
      \qquad \|\widehat L_h(k)-\widehat L_h(0)\|\le C|d| .          \tag{1}
$$
写 $a_s^2=X_s/s^3$，$X_s$ 为[零场立方磁化率](scale.md)，$h_s=1/(s^3 a_s)$。当 $0<h\asymp h_s$ 时
$$
                       \widehat L_h(k)\preceq C(s^{-1}+|d|)I.       \tag{2}
$$
若再有[非零全格距磁极限](../normalization.md)，得到逐频率的双向二次型比较
$$
   \boxed{\qquad
      \widehat L_h(k)\asymp
          (s^{-1}+|d|)\Pi+
              \frac{s^{-1}}{1+s^2|d|^2}(I-\Pi) .
   \qquad}                                                         \tag{3}
$$
约定 $d=0$ 时右侧为 $s^{-1} I$。零场相应为 $|d|\Pi$。比较不要求正场下的混合矩阵元逐项消失。特别在 $s|d|\gg1$ 时，可同时取两部分振幅比很大的速度。

## 任意场强的点态上界

由[任意正场中的分离两流 (2)](traverse.md)，两个间距至少 $r$ 的半径 $r$ 测试的交叉二次型一致有界。齐次正场保持各坐标面、面对角面的反射正性。因而[从分离窗到真实键](volume.md#分离窗与真实键)逐字使用，右侧的 $C\sqrt{V_R}$ 改为常数。具体地，令 $U_R$ 为 $1$ 加上相距 $2$ 到 $20R$ 的键对的距离四次幂乘 $|L_h(e,f)|$ 的最大值。距离为 $D$ 时，两端各保留 $\lfloor D/10\rfloor$ 步传播，用正转移和[联合谱锥](../../ward/flux/cone.md)给一步位移差的 $C D^{-5}U_R$ 界。也可按[空间正则化](../../infrared/decay.md#空间正则化)沿取到最大距离的轴和两条斜向格基作差分，此时只用相应反射面的正转移。两端平滑平均到半径 $\lfloor\delta D\rfloor$ 后，平均项给 $C_\delta D^{-4}$，位移误差给 $C\delta D^{-4} U_R$。取小 $\delta$ 吸收即得 (1) 的第一式。第二式将 $L_h(e,f)$ 关于 $e$ 的键中点反演对称，逐壳用 $|1-\cos(k\cdot x)|\le C\min(1,|d|^2|x|^2)$ 求和。

写 $\widehat L_h(0)=\rho(h) I$，由[齐次场的 Ward 恒等式](../../infrared/stiffness.md#与正场的对接)
$$
  \rho(h)=\frac{h^2}2\sum_x x_1^2 K_h(0,x),\qquad
  d^{\mathsf T}\widehat L_h(k)d
     =h^2\sum_x K_h(0,x)\big(1-\cos(k\cdot x)\big).                  \tag{4}
$$
正场下 $h^2\sum_x K_h(0,x)=hM(h)\asymp s^{-3}$，由[状态方程](../../lee/equation.md)。[横向尾 (5)](../screen/equation.md#内点与横向尾)给半径 $l$ 外同一总和的 $C l^{-3}$ 上界，故 $\rho(h)\le C/s$，证明 (2)。零场 $\rho(0)=0$ 来自零散度与连续性。

## 任意正温度的切向二次型

下面一步不需临界假设，也不需柱曲率。对齐次场 $h>0$，把某一轴作时间，写 $k=(\omega,p)$，$\widehat L_h(0,p)_{\rm tan}$ 为只留切向两个分量的主子阵。则
$$
              \boxed{\qquad
             \widehat L_h(\omega,p)
                     \succeq 0\oplus\widehat L_h(0,p)_{\rm tan}.
              \qquad}                                              \tag{5}
$$
尤其允许法向相位速度逐点选择来减小二次型。

先取有限自由截面，时间无限。$P$ 为沿时间连接两层的核 $\exp(\beta\sum_z\cos(\theta_z-\theta'_z))$，它是正卷积算子。$V_a$ 是单层内边带实相位 $a$、加本层纵场的乘法权。给定有限周期的实表 $(a_n,b_n)$，$b_n$ 给从 $n$ 到 $n+1$ 层的全部法向相位。把 $P$ 分为两个平方根，法向相位就由与 $P^{1/2}$ 对易的酉平移 $U_{b_n}$ 实现。故一周期传递可用下列算子乘积读取，
$$
        \prod_{n=1}^m P^{1/2} V_{a_n} P^{1/2} U_{b_n}.
$$
例如将时间作 $N$ 个周期的环，配分就是这个乘积的 $N$ 次幂的迹。每周期的极限对数配分至多为
$$
                   \sum_{n=1}^m\log\|P^{1/2} V_{a_n} P^{1/2}\|.
$$
在原始层变量上用严格正的连续核取首特征值即得，或先取两因子付 Hilbert–Schmidt 范数再让 $N\to\infty$。右侧每项恰为切向相位恒为 $a_n$、法向相位为零的每层对数配分。两边在相位为零时相等。对速度共同加实参数，比零点负二阶导数即可。有限截面上的正首特征值单纯，零点附近可解析求导，环迹除层数后的对数及其导数趋于首特征值对应量。也可把二次型直接读成平稳柱上时间差核的周期求和，因固定截面的余谱半径严格较小。

对周期表取单一法向频率的实部和虚部，得到 (5) 的有限截面形式，切向仍取任意复表。固定 $h>0$，在切向只用有限支撑表，先送截面至无穷。为说明时间求和可取极限，条件于两色绝对值，$j_e$ 的每一项含一枚横向自旋和一枚模至多一的纵向自旋，条件符号独立。因此
$$
             |E_h(j_e j_f)|\le\beta^2
                   \sum_{x\in e,\,y\in f} K_h(x,y)
$$
在有限图上也成立。由[固定正场下的统一指数尾](../../lee/screen.md)即可。固定位置读数用两余弦矩的自由穷竭。再以切向越来越大的归一平面波取局部频率，利用可和性及周期频率的稠密性得到 (5)。

逐个消去两个坐标，剩下一轴 $i$，有
$$
     \widehat L_h(k)\succeq
         \widehat L_{h,ii}(k_i e_i)e_i e_i^{\mathsf T}.             \tag{6}
$$
第二次消元时先将另一坐标的矩阵不等式限制到第一次保留的两个分量。故 (6) 对三个 $i$ 可相加后除以三。

## 磁标度给出的下界

现在假设非零全格距磁极限。先证
$$
               \widehat L_0(k)\succeq c |d|\Pi .                    \tag{7}
$$
由[严格磁指数](../endpoint/strict.md)，$1/2<\Delta<3/4$，故 $\sum_{Q_R}G^2\lesssim X_R^2/R^3$ 且 $X_R$ 正则变化次数为 $3-2\Delta$。用[四探针下界 (9)](../../infrared/square.md#同尺度的定量下界)，
$$
                  R\widehat L_{0,11}(0,1/R,1/R)\ge c .
$$
对任意 $R\to\infty$，$R\widehat L_0(p/R)$ 可取子列在 $p\ne0$ 的紧集上一致收敛，极限为 $f(|p|)(I-p p^{\mathsf T}/|p|^2)$。这里用[两流紧性与旋转](../../non-gaussianity/angular/peak.md#紧性与旋转)的证明，只用 (1) 给出的 $R^4 L_0([Rx])=O(|x|^{-4})$ 和 $R\widehat L_0(p/R)=O(|p|)$，不要求该文的极大性。具体地，离零空间差分由正转移给任意阶界，频率侧内区平滑卷积、外区分壳求导；[双镜面](../../infrared/stiffness.md#去掉第四谐波)所需复转角增长为 $e^{6|\Im\theta|}$，接触多项式由偶性和线性上界消去。因此每个极限都有 $f(\sqrt2)\ge c$。取 $R$ 使 $R|k|\to\sqrt2$，并用格上 $\widehat L_0(k)d=0$，得到小频率的 (7)。离开零点时，在[闭路表示](amplify.md#加远场的增量)中只留每个格方片的一次边界路。其均值在全格有统一正下界，因为固定四步、各点的振幅积分取固定内区间，配分比只改变有限条边。于是 $\widehat L_0(k)\succeq c |d|^2\Pi$，补全 (7)。

再看 (4)。有
$$
         c s^{-3}\min(1,s^2|d|^2)
            \le d^{\mathsf T}\widehat L_h(k)d
            \le C s^{-3}\min(1,s^2|d|^2) .                          \tag{8}
$$
上界由 (2)、(4) 及 $hM(h)\asymp s^{-3}$。下界用 $2K_h(0,x)\ge G(x)-M(h)^2$，见[横向核夹逼](../arm/vacuum.md#记号与抽路)。因 $M(h)\lesssim a_s$ 且 $G$ 在固定倍上有幂律，先取充分小的固定 $\delta>0$，在 $Q_{\lfloor\delta s\rfloor}$ 上有 $K_h(0,x)\ge c_\delta a_s^2$。只需最大半径附近的分离比较，内侧由[位置比较](../../infrared/scale.md)得到。对该盒取 $1-\cos(k\cdot x)$ 的平均，其下界为 $c_\delta\min(1,s^2 |d|^2)$，可用三个一维 Dirichlet 核的乘积或在小频率处直接取二阶矩。有限小 $s$ 取最近邻横向二点的正下界即可。由 (6) 和 (8) 因而有整体下界
$$
              \widehat L_h(k)\succeq
                   c\,\frac{s^{-1}}{1+s^2|d|^2}\,I .
$$
坐标为零时按连续性读取。结合[相位 Rayleigh 单调性](../../lee/phase/rayleigh.md)的 $\widehat L_h\succeq\widehat L_0$ 和 (7)，得 (3) 的下界。上界把测试分到 $d$ 的平行和垂直分量，用二次型三角不等式及 (2)、(8)。

由 (8) 也见 $\rho(h)\asymp s^{-1}$，故[横向二阶矩长度](../../lee/volume.md)与 $s$ 同阶。以上仍未证明横向指数质量有 $c/s$ 下界，亦未把齐次场二次型比较延伸到[两端钉扎、中间加场](../wall.md)的直接贯穿项。
