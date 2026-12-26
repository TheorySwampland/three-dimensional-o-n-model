# 交换子与总导数的矩形环代表

**研究推导，待复核。** 在[双侧短路径](path.md)的格点平面上工作。记
$$
      G=(Rh_*(H),R P_{\rm lat}),\qquad
      \mathsf H=RH,\quad P_M=\mathbf1_{\mathsf H\le M},\quad p=\mathcal P_R .
$$
$A,B$ 是支在 $W,U^c$ 上的[三分量正生成元](constant.md)，所有支撑均以 $R$ 计。采用[最终正谱截取前的精度](precision.md)。以下 $\doteq$ 表在某个 $P_{\lambda R}$ 输入上，**全输出**的算子范数误差至多 $C e^{-cR^\zeta}$，$\lambda,\zeta>0$ 可随固定几何与阶数减小。

## 任意固定括号

以 $A,B,G$ 的各个分量为字母，以 $\{X,Y\}=i[X,Y]$ 组合，取一份含 $k\ge2$ 枚字母的固定括号词 $D$。则有支在 $W\setminus U$ 的真实自伴算子 $D^\circ$，满足
$$
    \boxed{\qquad
              D^\circ\doteq D,\qquad
              \|D^\circ\|\le C_k R^k,\qquad
              \|D^\circ(\mathsf H+p)^{-k}\|\le C_k .
                     \qquad}                                      \tag{1}
$$
更强地，若 $D$ 由一个局部字母经过任意正次数的总平移导数 $\partial_j X=i[G_j,X]$ 得到，则
$$
          \boxed{\qquad
              \|D^\circ\|\le C_k R,\qquad
              \|D^\circ(\mathsf H+p)^{-1}\|\le C_k .
                     \qquad}                                      \tag{2}
$$

特别有 $J_{ij}\doteq\partial_i A_j\doteq-\partial_i B_j$，$0\le i,j\le2$，全部 $J_{ij}$ 及其任意固定阶总平移导数都保留环支撑的代表和 (2)。此处的通量仍是按整个矩形环给出的读数，没有拆成各条边上的积分。

## 用小闭路表示

每枚字母 $X$ 以独立实参数 $u$ 配 $e^{iu X}$。将每个括号换成群交换子 $V_1 V_2 V_1^* V_2^*$，递归得到 $V_D(u_1,\ldots,u_k)$。参数全小于某个固定小数时，内外两侧净位移均为零。对总平移字母 $G_j$，可按[两份的和 (2)](constant.md#结论)用同时移动两侧的路径代替，另有常数相位。确实，两指数的差直接沿总平移作 Duhamel 积分，输入始终留在原带。常数相位在群交换子中消去。故由[同终点的矩形环实现 (8)](path.md#同终点的差只用矩形环)，逐点有矩形环酉 $C(u)$ 与 $V_D(u)$ 及其伴随在 $\doteq$ 精度内相同。常数对所取小盒一致。

低于全部次数的混合项消失，因每个参数为零时 $V_D$ 就是恒等。逐层取一次项得
$$
                   \left.\partial_{u_1}\cdots\partial_{u_k}
                        V_D(u)\right|_0=iD .
$$
下面用绝对可和的格点值恢复这一项，不要求 $C(u)$ 光滑。

取 $h=a/R$，$a>0$ 固定充分小，使每个字母的谱模乘 $h$ 再乘它在 $V_D$ 中的出现次数仍小于 $\pi/2$。取实偶 Gevrey 窗 $\chi$，支在 $(-\pi,\pi)$，在 $[-\pi/2,\pi/2]$ 恒一，记
$$
              i\theta\chi(\theta)=\sum_{n\in\mathbb Z}
                                       c_n e^{in\theta}.
$$
$c_n$ 实且 $|c_n|\le C e^{-c|n|^\nu}$。于是
$$
           iD=h^{-k}\sum_{n\in\mathbb Z^k}
                          \left(\prod_j c_{n_j}\right)V_D(h n).
$$
先对每个字母用有限谱的自伴算子作范数逼近。有限谱时，展开所有乘积后每个参数的频率都在恒一区，故等式精确。再用绝对收敛和指数的范数连续性取极限即可。丢掉固定小盒外的值付伸缩指数小误差，盒内用 $C(hn)$，再取算子的虚部，得到 $\|D^\circ\|\le C_k R^k$ 和 (1) 的逼近。

## 输出带与一次能量界

将 $D$ 中的 $A,B$ 换为比较三元组 $A',B'$，记结果为 $D'$。由[比较算子的分块尾](constant.md#结论)，在 $P_{\lambda R}$ 输入上每个有限乘积都可逐个由左向右替换，代价伸缩指数小。右侧各算子在中间跨越固定正比例的能隙才会离开可用带，左侧只付 $R$ 的固定次幂。总平移在小带内的动量满足[低能谱锥](../modular/vector.md)，更高带用 $O(R)$ 的粗界。

对单个字母 $L$ 的比较版及固定整数 $l\ge0$，有
$$
               \|(\mathsf H+p)^l L(\mathsf H+p)^{-l-1}\|\le C_l .
$$
局部字母用分块界按行列求和，总平移用其与能量强交换。逐项相乘，得 $\|D'(\mathsf H+p)^{-k}\|\le C_k$。再用 $\doteq$ 和高能输入的粗范数得 (1)。

若只有一个局部字母，由[三方向的平滑](precision.md#整个三元组再作一次时空平滑)，$D'$ 本身具有同一个一次能量的分块界；在比较算子的固定原格支撑带上，$G$ 可用原能量和动量。故 $\|D'(\mathsf H+p)^{-1}\|\le C_k$，$\|D'\|\le C_k R$。要把这一界交给整个格点空间的环代表，取 $B_*=C_k R$ 使 $\|D'\|\le B_*$。以 $D'/B_*$ 和已得的 $D^\circ/B_*$ 作[Chebyshev 递推](../modular/clip.md#chebyshev-递推只在低能侧进行)中的 $X,Y$，对 $|Y|\ge2$ 的谱取逆。此时与 $[-1,1]$ 的距离已为常数，只需 $m=\lfloor cR^\nu\rfloor$ 与带间尾相容，在固定小原始带上得到
$$
                \|\mathbf1_{|Y|\ge2}P_{\lambda R}\|
                                      \le C e^{-cR^{\zeta'}}.
$$
因原代表范数仅为多项式，对它在 $[-2B_*,2B_*]$ 作谱截断不改 $\doteq$。截断仍在矩形环上，低高输入分别用 $D'$ 及截断后的粗范数，得 (2)。
