# 可测热窗上的严格响应

**研究定理，推导待复核。** 用[局部二次响应](localresponse.md)的真空、热改权和记号。$u$ 可以为任意有界非负紧支可测函数，$\int u>0$。取实磁窗 $h\in L^2$ 且 $z=P_T h\ne0$。在下列情形中的任一种，
$$
       \int u|z|^2>0
       \quad\text{或}\quad
       \int_B u>0\ \text{对某一开球 }B
                       \text{ 且 }\operatorname{curl} h=0\text{ 于 }B,
                                                                    \tag{1}
$$
均同时有
$$
      \boxed{\quad
         -\operatorname{Cov}(T(u),Y(h)^2)>0,\qquad
         -\operatorname{Cov}(T(u),e^{Y(h)})>0,\qquad
           \operatorname{Cov}(T(u),\cos Y(h))>0 .
           \quad}                                                  \tag{2}
$$
特别若 $\{\operatorname{curl}h=0\}$ 的开区域覆盖热窗的一部分正测集，就不需要热窗的支撑有内点。对磁窗紧集、质量紧段，若逐个窗均属上述情形，有共同正常数下界，热窗和固定热改权不变。这里未处理 $z$ 在热窗上几乎处处为零且旋度的分布支撑覆盖整个有效热窗、热窗又不从下控制任何非零光滑非负窗的所有情形。

## 转到全部质量

设任一式为零。三种非负性和[给定热场和的正核](localresponse.md#乘对称热权仍有正核)适用于可测热窗，由局部热矩逼近即可。仍可先撤去预先的改权，再由任一紧支改温保留零值及[质量耗尽](../gauge/unique.md#结论)，得到几乎每个其它质量 $s$ 的齐次真空中该式都为零。
取一段相对大质量 $s\in[a/r^2,b/r^2]$，$0<a<b$ 固定。由[空间总变差极限 (1)](thermaldensity.md#结论)及[复源版本 (1)](heatdensity.md)，在 $r\to0$ 时得
$$
                          \int u|z|^2=0 .
$$
因此只须考虑第二种情形。此时 $z$ 在 $B$ 内旋度、散度均为零，故调和。由 $\int_B u>0$，解析性给 $z=0$ 于整个 $B$。下文直接用 $z$ 代替 $h$。

取一枚 $c>0$ 使 $E=B\cap\{u\ge c\}$ 有正测度，必要时缩到严格内球。所有 $E$ 上有界非负热窗都给同一零值。在第一个协方差为零的情形，[空球内的解析密度](gapdensity.md)说明 $A_s(\cdot;z,z)$ 在球上实解析。因其在 $E$ 上几乎处处为零，密度在球上恒为零，与[每一开集的严格性 (1)](localresponse.md)矛盾。以下只处理指数。

## 周期只在交集上平移

令 $\epsilon=1$ 或 $i$，分别对应实源和虚源。对有界的非负热窗 $f$，记
$$
              m_{s,f}(k)=\frac{\mathbb E_s[T(f)e^{\epsilon Y(k)}]}
                                           {\mathbb E_s e^{\epsilon Y(k)}} ,
               \qquad
         A_s(f;p,k)=-\operatorname{Cov}_s(T(f),Y(p)Y(k)).
$$
对 $E$ 上的任意非负 $f$，按[实源周期](thermalsource.md#若取等则产生周期)或[虚源周期](thermalsource.md#一份虚磁源)，$z$ 是 $m_{s,f}$ 的周期。
固定方向 $j$，以 $\tau_\delta z(x)=z(x-\delta e_j)$ 平移。置
$$
               E_\delta=E\cap(E+\delta e_j),\qquad
                         p=\tau_\delta z-z .
$$
若 $0\le f\le\mathbf1_{E_\delta}$，则 $p$ 是 $m_{s,f}$ 的周期。对任意实 $k\in L^2$ 和固定有界质量段，在 $|\delta|\le1$ 时有
$$
                |A_s(f;p,k)|
                       \le C_k\sqrt{A_s(f;p,p)}\,\|p\|_2 .
                                                                    \tag{3}
$$
确实 $Dm_{s,f}(p)[k]=Dm_{s,f}(0)[k]$，而 $D^2m_{s,f}(0)[p,k]=-\epsilon^2 A_s(f;p,k)$。沿 $p$ 作 Taylor，三阶余项所需的是
$$
       |D^3m_{s,f}(\theta p)[p,p,k]|
             \le C\sqrt{A_s(f;p,p)}\,\|p\|_2\|k\|_2,\qquad
                                      0\le\theta\le1 .
$$
如[混合导数 (2)](fullphase.md#混合导数)，将第一行固定为 $Y(p)$，第二行取 $e^{\epsilon Y(l)}$，所得核为
$-2\epsilon^{-1}(\mathbb E_s e^{\epsilon Y(l)})^2 Dm_{s,f}(l)[p]$。在 $l$ 上再作 $p,k$ 两次微分，第二行的范数分别付相应的二阶窗范数。分母有正下界，所有估计由磁通次高斯性和热槽固定盒上的二阶矩给出，一致适用于上述 $f$。故 (3) 成立。

取任意有界质量区间 $I$。由[质量平均的负阶范数界 (3)](fullphase.md#混合导数)，
$$
        \int_I A_s(\mathbf1_E;p,p)\,ds
                         \le C_I\|p\|_{H^{-1}}^2=O(\delta^2).
$$
故 (3) 除以 $|\delta|$ 后的质量积分为 $o(1)$，因为 $\|p\|_2=o(1)$。对任意 $0\le f\le\mathbf1_E$，还需加回 $E\setminus E_\delta$。按 $A_s$ 的 Cauchy 及同一质量积分界，除以 $|\delta|$ 后代价至多
$$
             C_I\left(\int_I A_s(\mathbf1_{E\setminus E_\delta};k,k)
                                                 \,ds\right)^{1/2}
                              =o(1).
$$
这里仅用 $\mathbf1_E$ 的平移连续和协方差按局部热窗 $L^2$ 连续。又 $p/\delta\to-\partial_j z$ 于 $H^{-1}$，同一估计使混合响应在 $L^1(ds)$ 收敛。因此
$$
       A_s(f;\partial_j z,k)=0\quad\text{对几乎每个 }s\in I
                                  \quad(0\le f\le \mathbf1_E).
                                                                    \tag{4}
$$
右侧的读法是每个固定 $f,k$ 单独取零测例外。以下仅用可数多个这种等式。对光滑 $f,k$，负阶延拓就是[分布公式 (1)](gapdensity.md)，由同一差商平移到 $f,k$ 即知。

## 由空球读回协方差

选一只严格内球 $B_1\Subset B$，使 $E\setminus\overline B_1$ 仍有正测度。令 $k$ 为支在 $B_1$ 内的光滑磁窗。按[空球密度](gapdensity.md)，(4) 的左边在 $B\setminus\overline B_1$ 关于热槽有实解析密度，并且只要在 $B$ 内离开 $\operatorname{supp}k$ 就有同样结论。确实在这个区域 (1) 的分布值可以用可测热窗读取。把窗在共同紧支内光滑逼近，保持上确界并按 $L^2$ 收敛，(4) 左侧按质量积分的连续性仍由上一段两端 Cauchy 得到，只需用 $|f-f'|$ 代替删去部分的指标。对固定质量，解析密度的窗配对也收敛，故几乎处处二者相等。

取 $E\setminus\overline B_1$ 中严格落在该区域的一枚正测度子集。在此子集上按有理盒截取可数个热窗，由 (4) 解析密度几乎处处消失。于是对几乎每个 $s$，它在 $B\setminus\operatorname{supp}k$ 中接触外圈的整个连通分支上恒为零。特别，若 $k$ 支在一枚小闭球 $B_2\subset B_1$，对任意 $f\in C_c^\infty(B\setminus B_2)$ 均有零配对。

在 $B_1$ 内支取[局部乘积 (1)](currentproduct.md#读数及结论)，把热槽在无荷真空中心化。每个固定充分高的层，用光滑窗逼近磁模板，取 $B_2$ 为包住模板、避开两热窗的小球。因两热窗相远，这可逐个角点选择。以上零值对每个角点在质量一阶矩成立，可乘任意固定光滑紧支 $\varphi$ 积分。撤去磁窗的光滑逼近，用 (4) 前的质量积分 Cauchy 界即可。把分布导数 $\partial_j z$ 用差商实现后，整体平移把差商转到 $\varphi$，于是
$$
                \mathbb E_s[Y(z)\mathcal O_h(\partial_j\varphi)]=0
                                  \qquad\text{对几乎每个 }s .
$$
此处 $h$ 为高度。固定高度的平移积分及差商极限用热磁固定阶矩，故也在 $L^1(ds)$ 成立。

由[外部配对 (1)](strongproduct.md#结论)取高度趋于无穷，$Y(z)$ 只读 $B$ 外，故
$$
                          \partial_j C_s z=0\qquad\text{于 }B_1 ,
$$
$C_s$ 为 $Y$ 的协方差算子。可取可数稠密的 $\varphi$ 和可数个质量区间，得到几乎每个实质量 $s$ 上的三个方向同时成立。

最后 $z=0$ 于 $B_1$。照[逐个取出 Yukawa 核](localresponse.md#逐个取出-yukawa-核)，现在得到对每个正谱质量 $M$，
$$
           \nabla(-\Delta+M^2)^{-1}z=0\qquad\text{于 }B_1 .
$$
只需将该处向量测度中的 $V_M$ 改成 $\partial_j V_M$，在严格内球上对核多求一次导数至多在 $M$ 大时多付一阶多项式，$M\le1$ 时由到 $z$ 支撑的正距离仍有统一界。因各分量满足齐次 Helmholtz 方程且 $M>0$，常数只能为零。按[一整段质量](localresponse.md#取得一整段质量)取严格移动的壳，删去零测的质量集合仍留下有聚点的无穷多不同壳质量，故由同一 Laplace 唯一性得 $z=0$ 于全空间。矛盾证明 (2)。

紧集一致性同[开集版本](localresponse.md)的对角实现，固定可测热槽用[局部热矩 (1)](../guard/thermal.md#结论)逼近即可。
