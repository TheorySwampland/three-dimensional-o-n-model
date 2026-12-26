# 任意固定剂量的两色镜奇报告

**研究推导，待复核。** 取[小端点标签](shape.md)的三维自由 XY。先给出原格上两色报告的实际估计，再在非高斯伸缩协变子列上去掉剂量上界。这里的剂量按整盒单位计，盒内可保留全部白噪声坐标。无需柱曲率、正边界或真实磁场的连续 Markov 性。

## 整盒报告

在 $Q_r$ 的均匀概率测度 $\nu$ 上以 $L^2(\nu;\mathbb R^2)$ 为实测试空间。记
$$
        X(\xi)= A_r^{-1/2}s_\xi,\qquad Y=\lambda X+W,
$$
其中 $W$ 是独立标准白噪声，报告按内积读取。等价地在每个格点读标准差为一的独立高斯加上 $|Q_r|^{-1/2}\lambda X(\xi)$。任取关于两个内部坐标反号分别为偶的可测函数 $|F(Y)|\le1$，记 $Z=E[F(Y)\mid X]$。$M$ 反射过中心的一个坐标。$H$ 为[式 (1)](shape.md#格点结论)的远半空间函数或允许覆盖小端的大磁窗，分别写
$$
             J_H=\|H\|_2,\qquad J_H=C^j\sqrt{j!}\,L_R .
$$
则用同一 $\Gamma,a,t,N$，在 $\lambda^2\Gamma\le c$ 时有
$$
   \boxed{\quad
        |E[((1-M)Z)H]|
         \le C J_H\,a t\,N^6 \lambda^2\Gamma
                                   \exp(C\lambda^2\Gamma N).
       \quad}                                                       \tag{1}
$$
因而任给 $\epsilon>0$，在 $\lambda^2\Gamma\le c_\epsilon$ 下可取 $C_\epsilon J_H\,a t^{1-\epsilon}\lambda^2\Gamma$。普通偶读数只需共同反号为偶，左侧换成协方差后上界为 $C J_H a\lambda^2\Gamma$，此时大端的 $L_R$ 可省去。

事实上先对纯噪声作[整表 Hermite 展开](../concentration/white.md#在所有坐标上只用一次-cauchy)。独立高斯平移的第 $k$ 阶系数是信号的张量幂，作用于 $H$ 后为相应的磁矩核。两种内部反号消去两色次数不全为偶的项，常数项被镜奇差消去。对这份带号密度取纯噪声二阶范数，平方后由[点表结论](shape.md)得
$$
             C J_H^2 a^2t^2 N^{10}
                    \sum_{k\ge2}(C\lambda^2\Gamma)^k(1+N/k)^k.
$$
内部颜色次序至多 $2^k$ 已计入常数。由 $(1+N/k)^k\le 2^k(1+N^k/k!)$，开根即得 (1)。普通版本同理。

## 非高斯伸缩协变场

现在取协方差 $\delta_{ij}|x-y|^{-q}$、无接触、$1<q=2\Delta<3/2$ 的**非高斯伸缩协变磁场聚点**，用
$$
       X(\xi)=s^\Delta\Phi(z+s\xi),\qquad \xi\in Q_1
$$
取代原格信号。白噪声仍配均匀概率测度。$H$ 为距 $z$ 至少一的坐标半空间中的任意平方可积读数，或 $Q_1(z)$ 上的 $j$ 枚有界实分量磁腿的乘积，权绝对值不超过一。取 $s\le1/16$，$J_H$ 中令 $L_R=1$。对每个 $\epsilon>0$ 有常数 $C_\epsilon,A_\epsilon<\infty$，对所有实 $\lambda$ 都有
$$
    \boxed{\qquad
       |E[((1-M)Z)H]|
           \le C_\epsilon \lambda^2
              e^{C_\epsilon|\lambda|^{A_\epsilon}}
                           J_H s^{q+1-\epsilon}.
           \qquad}                                                  \tag{2}
$$
大端可为任意固定有界紧支向量磁窗的余弦，将 $J_H$ 换成依赖探针的常数即可。普通偶读数的协方差有 $s^{q-\epsilon}$ 版本，无需两色次数各偶。由共同转动与伸缩可换单位、方向。

关键在于所有 $k$ 下同时有一条不带 $s$ 的严格阶乘上界。令 $P_\xi$ 表示任意颜色表的 $k$ 腿乘积，位置各自独立在 $Q_1$ 内取。按[固定点磁矩的严格阶乘](../concentration/anchor.md#实磁矩的严格阶乘)，存在 $\eta>0$ 使
$$
  \begin{split}
     \sup_{\|f\|_{L^2(\nu^k)}\le1}
                   \left\|\int f(\xi)P_\xi\,d\nu^k\right\|_{L^2(\Phi)}
       &\le \|E[P_\xi P_{\xi'}]\|_{L^2(\nu^{2k})}^{1/2}\\
       &\le C^k(k!)^{1/2-\eta}.
  \end{split}                                                       \tag{3}
$$
确实 $2k$ 点核的 $L^1$ 界用非负实矩及[体窗固定幂增压](../coboundary/power.md)给严格阶乘，$L^p$ 界用 Wick，$2<p<3/q$。在二者间插值，再用 $(2k)!\le 4^k(k!)^2$。任意联合权的积分按简单矩形权逼近定义，(3) 也证明其存在。

由 (3) 和普通 Cauchy，(2) 所需的每阶核都有 $C^k(k!)^{1/2-\eta}J_H$ 的二阶界。另一方面，[幂律场的镜奇点表](shape.md#连续场)给出 $C_\delta^k\sqrt{k!}\,J_H s^{q+1-\delta}$。取二者的几何平均，严格阶乘项的权重取充分小的固定正数，$\delta$ 充分小。得到
$$
       \left\|E[((1-M)P_\xi)H]\right\|_2
           \le C_\epsilon^k(k!)^{1/2-\eta_\epsilon}
                                        J_H s^{q+1-\epsilon}
$$
且 $\eta_\epsilon>0$。现在平方级数除去 $J_H^2 s^{2(q+1-\epsilon)}$ 后至多为
$$
                \sum_{k\ge2}\frac{(C_\epsilon\lambda^2)^k}
                                         {(k!)^{2\eta_\epsilon}} .
$$
在 $k\asymp (1+|\lambda|)^{1/\eta_\epsilon}$ 的充分大常数倍处分尾即可得 (2)。普通版本相同。

为说明密度识别，先读任意有限分格的正交坐标。固定维数上，信号的任意二次指数矩有限，由 (3) 或[固定幂增压](../coboundary/power.md)逐坐标即得。因此先在信号截断下展开高斯平移密度，再由二次指数矩在纯噪声的 $L^2$ 下去掉截断，任意固定 $\lambda$ 都适用。对真实报告律用递增分割的条件期望逼近一般 $F$，保留内部对称与上确界，取限即得整盒版本。普通及镜奇界都包含任意可测后处理，后处理中的附加随机化须独立。

## 两端报告

两个盒半径为 $s_1,s_2$，中心最大坐标距为 $D\ge64\max_i s_i$。按各自单位取上述报告和 $Z_i$，两张局部反射面 $M_i$ 可各自选取。式 (2) 有乘积形式
$$
  \left|E[((1-M_1)Z_1)((1-M_2)Z_2)]\right|
   \le \prod_{i=1}^2
     \left[C_\epsilon\lambda_i^2 e^{C_\epsilon|\lambda_i|^{A_\epsilon}}
                                     (s_i/D)^{q+1-\epsilon}\right].
                                                                    \tag{4}
$$
确实[点标签证明](shape.md#整体推开)中远半空间一行先给对任意单位联合权的**反射范数**，再用反射 Cauchy。故同一范数可用来代替 (2) 的左侧，右侧省掉 $J_H$。具体地，对 Hermite 展开的每个齐次项分别用反射范数和 (3)，后者仍由普通二阶范数上盖。第 $k$ 项在除以 $\sqrt{k!}$ 的系数规范下乘 $C_\epsilon^k|\lambda|^k(k!)^{-\eta_\epsilon}$，可绝对求和。法向和切向均适用。对两盒之间的坐标中垂面再用一次反射 Cauchy 得 (4)。在原格同理可把 (1) 的两个费用相乘。

在 $q>1$ 时可使 (2) 的幂严格大于二。这对**每个固定剂量**成立。若把一盒分成 $m^3$ 个小格，每小格按自身单位取标准剂量，折合到母盒时 $\lambda=m^{3/2-\Delta}$。这里的指数型常数尚不能以 $m$ 的固定幂上盖，因而没有由此推出[真实矩形梯度条件](../mirror/rectangle.md#矩形条件)下所需的全部局部得分估计。
