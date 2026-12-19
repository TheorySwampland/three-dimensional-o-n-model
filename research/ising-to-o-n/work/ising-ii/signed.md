# 有符号同轴背景中的纵横比较

在任意有限无自环图上取单位圆自旋 $(X_i,Y_i)$，权重为
$$
 \exp\left(\sum_{i<j}[B_{ij}X_i X_j+A_{ij}Y_iY_j]+\sum_i b_i X_i\right),
 \qquad A_{ij}\ge |B_{ij}|,\quad b_i\in\mathbb R .
$$
则任意两点（允许重合）满足
$$
 \boxed{\quad
 |\operatorname{Cov}(X_i,X_j)|\le\langle Y_iY_j\rangle .\quad}             \tag{1}
$$
特别地，普通铁磁 XY 在任意有符号的同轴背景下成立。右侧仍在**同一个**背景中测量。本文没有把它换成零场的横向二点。普通等耦合平面情形也可由[带荷实稳定比较](../walsh/finite/pencil.md#荷变量与二元实稳定性)的多元实稳定多项式对两种荷变量分别用二阶 Rayleigh 比较推出。以下的四变量证明另处理不等耦合，并证明三分量球面、第三分量 $U$ 的边作用为 $C_{ij}U_iU_j$、$|C_{ij}|\le A_{ij}$ 时的同一比较。

## 四个变量的判据

对矩阵的输入和输出位均使用原编码，核为
$$
 \mathcal K_M(x,y)=\sum_{\sigma,\tau} M_{\sigma\tau} x^\sigma y^\tau .
$$
不要求保持 $1$ 的总数，只要求保持奇偶。对非负的二位实对称矩阵
$$
 R=\begin{pmatrix}
 a&0&0&f\\
 0&b&e&0\\
 0&e&c&0\\
 f&0&0&d
 \end{pmatrix}
$$
核为
$$
 a+b x_2y_2+c x_1y_1+d x_1x_2 y_1y_2+
             e(x_1y_2+x_2y_1)+f(x_1x_2+y_1y_2).
$$
若矩阵非零，其核在所有变量取开右半平面时不为零，当且仅当
$$
 \sqrt{ad},\quad \sqrt{bc},\quad e,\quad f                                \tag{2}
$$
每个数都不超过其余三个数的和。

为证明，四变量均乘 $-\mathrm i$，变成检验实多仿射多项式
$$
 p(z)=a-\sum_{i<j}m_{ij}z_i z_j+d z_1z_2z_3z_4
$$
在开上半平面乘积的稳定性，其中 $m_{ij}\ge0$。由 [Brändén 的实多仿射判据，亦见 Borcea–Brändén–Liggett 定理 4.1](https://arxiv.org/pdf/0707.2340#page=21)，等价于所有实点上 $\partial_i p\partial_j p-p\partial_{ij}p\ge0$ 对各对 $i,j$ 成立。对 $1,2$ 一对，记 $u=z_3,v=z_4$，差为
$$
 \begin{aligned}
 &a m_{12}+m_{13}m_{23} u^2+m_{14}m_{24}v^2+d m_{34}u^2v^2\\
 &\hspace{20pt}+(m_{13}m_{24}+m_{14}m_{23}-ad-m_{12}m_{34})uv .
 \end{aligned}
$$
令 $r=\sqrt{m_{13}m_{24}}$、$s=\sqrt{m_{14}m_{23}}$、$p_0=\sqrt{ad}$、$q=\sqrt{m_{12}m_{34}}$。当 $uv\ne0$ 时，将第一行除以 $|uv|$，分别对 $|u/v|$ 与 $|uv|$ 取下确界，得 $2rs+2p_0q$，零系数时用同一下确界。故条件为
$$
 |r^2+s^2-p_0^2-q^2|\le 2rs+2p_0q,
$$
也即 $|r-s|\le p_0+q$ 且 $|p_0-q|\le r+s$。各对仅置换四个数，$uv=0$ 时原差自动非负，这证明 (2)。

设 $s_0=\operatorname{Tr}R>0$，按 $R/s_0$ 取期望，用 $\sigma^1,\sigma^2,\sigma^3$ 表示 Pauli 矩阵，$\sigma^3=\operatorname{diag}(1,-1)$。由 (2) 有
$$
 \left|\operatorname{Cov}_R(\sigma_1^3,\sigma_2^3)\right|
  =\frac{4|ad-bc|}{s_0^2}
  \le \frac{4(e+f)(\sqrt{ad}+\sqrt{bc})}{s_0^2}
  \le \frac{2(e+f)}{s_0}
  =\langle\sigma_1^1\sigma_2^1\rangle_R .                               \tag{3}
$$

## 基本作用

对于实数 $A,B,C$ 和 $t\ge0$，取
$$
 M=\exp\{t[A\sigma_1^1\sigma_2^1+B\sigma_1^3\sigma_2^3+
 C\sigma_1^2\sigma_2^2]\}.
$$
当 $A\ge\max(|B|,|C|)$，它具有上述形式，且
$$
 \begin{aligned}
 a=d&=e^{tB}\cosh(t(A-C)),& f&=e^{tB}\sinh(t(A-C)),\\
 b=c&=e^{-tB}\cosh(t(A+C)),& e&=e^{-tB}\sinh(t(A+C)).
 \end{aligned}
$$
各项非负，$a\ge f,b\ge e$。余下两条 $a-f\le b+e$、$b-e\le a+f$ 恰由 $-A\le B\le A$ 给出。因此核在右半平面稳定。任意一位的 $e^{b\sigma^3}$ 也有此性质，因核为 $e^b+e^{-b}xy$。

串接两位时先用不交变量乘核，再对每对待接变量 $u,v$ 作
$$
 f\mapsto (1+\partial_u\partial_v)f\big|_{u=v=0}.
$$
部分迹使用相同收缩。此操作保持右半平面稳定或给零，见[二态矩阵拼接](../continuity/heisenberg.md#二态矩阵的拼接)。也可依次取 $\partial_u f/f$、$\partial_v\partial_u f/\partial_u f$，若对应偏导不恒为零，则两对数导数在右半平面乘积内均有严格正实部，乘积不能取负实值。再用 Hurwitz 特化到零。核乘积及非零系数极限同样保持稳定性。

全对称投影的核也稳定。任意两位的交换 $P$ 满足
$2P-I=\sum_{a=1}^3\sigma_1^a\sigma_2^a$，故 $e^{t(P-I)}$ 属于刚才的基本作用乘正系数。取生成置换群的相邻换位，$\sum(P-I)$ 的每项负半定，公共零空间就是全对称子空间。对其指数用 Lie 乘积公式，再送时间至无穷即可得到投影。

## 取经典极限并压到圆周

每个点取 $m$ 位，$S_i^a=m^{-1}\sum_{k=1}^m\sigma_{i,k}^a$。在三分量模型中以 $S^3,S^1,S^2$ 分别取代 $X,Y,U$。另允许在经典指数中加入
$$
 \lambda\sum_i(X_i^2+Y_i^2),\qquad \lambda\ge0 .
$$
对应的量子指数 $H_m$ 将此项换成 $\lambda\sum_i[(S_i^3)^2+(S_i^1)^2]$，每一异位项使用基本作用 $A=B\ge0,C=0$，同位项为常数。其余各边用上述 $A,B,C$。实纵场 $b_i$ 可逐点取任意实值。

以 $Q_m$ 表示各点对称投影的张量积。$R_m=e^{H_m/2}Q_m e^{H_m/2}$ 的核由 Lie 乘积公式和上述比较稳定。$R_m$ 为实对称、逐项非负、保持总奇偶的非零半正定矩阵。对除两个观测位以外的所有位取部分迹，所得矩阵仍满足这些条件，故 (3) 成立。逐位平均并送 $m\to\infty$ 的依据同[易面定理的经典极限](lorentz.md#有限矩阵和经典极限)。若两个位恰为同一位，单独用 $\operatorname{Var}(\sigma^3)\le1=\langle(\sigma^1)^2\rangle$。于是对带上述 $\lambda$ 项的三分量模型得到 (1)。

最后在每个格点的参考球面概率上乘 $e^{-\lambda U_i^2}$ 并单独归一化。这只改变前述 $\lambda$ 项一个常数。令 $\lambda\to\infty$，均匀球面上 $U_i$ 在 $[-1,1]$ 均匀，给定后其余两坐标为半径 $\sqrt{1-U_i^2}$ 的均匀圆周，故归一化单点律弱收敛到单位圆周。有限图其余作用和观测都连续有界，配分函数极限为正，得到圆周上的 (1)。

## 对裁短弦的限制

若试把[逐点弦定位](annulus/chord.md)用在 $N-1$ 个活动方向，就会只剩一个未用方向。投影密度带有因子 $(1-|u|^2)^{-1/2}$。直接定位后的目标相应为本页的圆周模型，还要给每点的 $X$ 坐标乘以裁短到任意区间上的非负仿射函数的幂。一个完整支撑的情形可直接处理。若每点的额外权重都是有限多个 $a+bX$ 的乘积，其中每个 $a\ge|b|$，则 (1) 仍成立。只须在该点选择互不相同的位，各插一份 $a+b\sigma^3$。为了对称，可把对角权置于两个全对称投影之间，乘积核仍稳定。压缩到对称子空间后，插入的权等于从该点全部位无放回抽样的平均，和各因子 $a+bS^3$ 的乘积只差 $O(1/m)$ 的算子范数，因为固定次数有放回抽样发生重复的概率是 $O(1/m)$。故同一经典极限论证适用。

但单点区间截断的对称投影一般不保持右半平面稳定。例如 $m=4$，仅允许 $1,2,3$ 个位取 $1$。把所有输入变量取同一个值，输出变量也取同一个值，二者的积记为 $z$。投影核成为 $4z+6z^2+4z^3$，有非实零点，而任一非实数都能写为两个右半平面数的积。反向使用[齐次 Lorentzian 核](lorentz.md)时，本页用来压到圆周的基本作用含有 $00$ 与 $11$ 的互换项，输入取补后不再齐次。因此上述两条证明没有解决带一般裁短区间的圆周模型，也尚未据此证明 $N-1$ 个活动方向的一般算子范数界。
