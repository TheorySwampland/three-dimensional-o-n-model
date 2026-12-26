# 沿一根时间轴共同变形全部磁窗的有界解析延拓

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，沿任意一列 $L\to\infty$ 假设
$$
       \Phi_L(f)=z_L L^{-3}\sum_{n,x}
                            f(n/L,x/L)\cdot s_{(n,x)}
$$
的场律及二阶矩收敛到 $\Phi$，二点在对角无接触质量。$f$ 为实二分量光滑紧支测试。无需标准柱曲率、全列收敛、伸缩协变、平面迹或真磁场 Markov 性。

令 $a(t)>0$、$b(t)\in\mathbb R^2$ 为光滑实函数，记
$$
      T(t)=\int_0^t a(s)\,ds,\qquad Y(t)=\int_0^t b(s)\,ds,\qquad
             F_{a,b}(t,x)=(T(t),x+Y(t)).
$$
取 $f^{a,b}$ 为将 $f(t,x)\,dt\,dx$ 沿 $F_{a,b}$ 推前的密度，即
$f^{a,b}(T(t),x+Y(t))=f(t,x)/a(t)$。只须在包含零点及 $f$ 时间投影的紧区间讨论变形。以下参数 $a,b$ 可在任意固定有限维实仿射族中变化。则
$$
                \mathcal C_f(a,b)=E\exp(i\Phi(f^{a,b}))
$$
在下述复域有模至多一的全纯延拓，
$$
       \boxed{\qquad
           \operatorname{Re}a(t)>0,\qquad
                    |\operatorname{Im}b(t)|<c\,\operatorname{Re}a(t)
                        \quad\text{对所有 }t .
            \qquad}                                                  \tag{1}
$$
$c$ 只依赖原格联合谱锥。特别不限制 $\operatorname{Im}a$。不在复位置取光滑窗的点值。选择任一欧氏法向作为时间均可，由[磁场极限的欧氏对称性](../../os/field.md)。对有多个相互重叠磁窗的联合特征函数，所有窗使用同一变形，界与频率表及窗形无关。

## 一个一阶界

以 $\chi(f)=E e^{i\Phi(f)}$。取任意光滑速度 $v(t)\in\mathbb R^3$，则
$$
      \left| E\left[e^{i\Phi(f)}
                 \Phi\!\left(\sum_{\alpha=0}^2
                          \partial_\alpha(v_\alpha f)\right)\right]\right|
           \le C \|v'\|_\infty(1-|\chi(f)|^2).                      \tag{2}
$$
只须在所用时间区间上取导数范数。去掉常数平移后用 $a=1+\lambda v_0'$、$b=\lambda v_{\rm tan}'$，在半径 $c_1/\|v'\|_\infty$ 内应用 (1) 以及圆盘 Schwarz 引理，先以圆盘自同构将 $\chi(f)$ 送至零。模为一时用最大模原理。沿实轴的导数由推前密度直接求出，使用二阶矩连续性。类似的固定高阶估计也可由 Cauchy 得到。这是特征函数的有界变分，尚未由此断言场律相对原律有可积得分。

## 原格上的共同采样路径

将时间起点改在测试支撑以前的 $t_*$，对实参数只改变一次公共平移。以原格步长将测试时间分成 $O(L)$ 段，记节点 $s_k$，长度 $1/L$。取整端点时可在支撑外多留一步。沿第 $k$ 步使用[有漂移的传播](drift.md)，参数为
$$
        z_k=L\int_{s_{k-1}}^{s_k} a,\qquad
         w_k=L\int_{s_{k-1}}^{s_k} b .
$$
两根切向轴均加固定实对称跳率 $B$，在所考虑的紧参数集上取 $B>\sup|\operatorname{Re} b|$。以 $P$ 为整层正转移，切向动量为 $p$。对应算子为
$$
    K_k=\exp\!\left(z_k(P-1)+ B\sum_{j=1}^2(\cos p_j-1)
                              + i\sum_{j=1}^2 w_{k,j}\sin p_j\right).
$$
由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，$\sum_j|\sin p_j|\le C(1-P)$。因此在 (1) 下每个 $K_k$ 是二阶收缩。此处只要二阶，不需约束 $|\operatorname{Im}z_k|$。取时间零层上的相位乘子
$$
       M_k(X)=\exp\!\left(i z_L L^{-3}
                      \sum_x f(s_k,x/L)\cdot X_x\right).
$$
则 $\langle1,K_1 M_1\cdots K_n M_n1\rangle$ 全纯且模至多一。对实参数，它等于
$$
       E\exp(i W_L),\qquad
       W_L=z_L L^{-3}\sum_{k,x}
                      f(s_k,x/L)\cdot s_{(N_k,x+J_k)}
$$
的特征函数值，$N_k,J_k$ 为全窗共用的独立增量跳跃路径，独立于场。$N_k$ 的增量为均值 $z_k$ 的 Poisson，$J_k$ 各坐标的增量为均值分别是 $(B\pm w_{k,j})/2$ 的两个独立 Poisson 之差。由[真层 Markov 性](../../ising-ii/plane.md)及转移与平移可交换，从末端逐次取条件均值即得。

## 不用面迹的二阶逼近

以下对固定实参数，略去平移后仍写 $T,Y$，有
$$
         E N_k=L T(s_k),\qquad E J_k=L Y(s_k),
        \qquad \sup_k E\big(|N_k-E N_k|^2+|J_k-E J_k|^2\big)\le C L .
$$
证明
$$
                         \|W_L-\Phi_L(f^{a,b})\|_2\longrightarrow0 . \tag{3}
$$
若时间起点或原格端点取整导致均值多出有界量，则以下估计不变。

写 $G(n,x)=E s_0^1 s^1_{(n,x)}$。二阶矩收敛及正二点给
$$
 \begin{aligned}
      z_L^2 L^{-3}\sum_{|n|,|x|\le A L}G(n,x)&\le C_A,\\
      \lim_{\delta\downarrow0}\limsup_L
                   z_L^2 L^{-3}\sum_{|n|\le\delta L,\ |x|\le A L}
                                             G(n,x)&=0 .            \tag{4}
 \end{aligned}
$$
第一式可用固定大窗的方差。第二式在 $|n|,|x|\le\epsilon L$ 内由无接触得到。具体用固定尺度 $\epsilon$ 的光滑非负窗自相关上盖位移小球指标，体积归一后取极限再令 $\epsilon\downarrow0$。在 $|x|>\epsilon L$ 处，用[两尺度点值界](../../infrared/scale.md#结论与临界点)及第一式得 $z_L^2 G(n,x)\le C_{\epsilon,A}$，代价至多 $C_{\epsilon,A}\delta$。

展开 (3) 左边的平方，涉及路径与自身、路径与固定格窗、固定格窗与自身三种配对。对路径节点用宏观时间坐标 $T(s_k)$，固定格窗用 $j/L$。先割去这两个宏观时间坐标相距小于 $2\delta$ 的部分。该部分在三项中均可一致略去，理由如下。

* 每个固定 $k$ 及真实时间差 $n$，均有
$$
                    \sum_{k'}\Pr\{N_{k'}-N_k=n\}\le C .
$$
确实，对 $n\ge0$ 和 $k'\ge k$，Poisson 参数各相距至少 $\inf a>0$，函数 $u\mapsto e^{-u}u^n/n!$ 单峰、积分一、上界一。另一时间顺序相同。若另一端是确定格时刻 $j$，则对 $j$ 求和至多一。
* 在被割去部分，实际时间差超过 $4\delta L$ 的概率至多 $C_\delta e^{-c_\delta L}$，由 Poisson 指数矩得到。相应贡献趋零，因 (4) 给 $z_L^2\le C L^3$。对其余项，固定时间差和两个切向移位，空间双和至多 $C L^2\sum_{|x|\le A L}G(n,x)$，适当增大 $A$ 即可。此处可用[二点的逐坐标单调性](../../infrared/scale.md#自由态与两个方向的反射)把平移后的方块放回原点。先对 $k'$ 或 $j$ 求和，再对一端的 $O(L)$ 个时刻求和，正好只须 (4) 的第二式。

余下部分用连续截断，宏观时间差至少 $\delta$。在 $|n|\ge\delta L/2$ 上有
$$
    \sup_x z_L^2 G(n,x)\le C_\delta,\qquad
     \sup_x z_L^2|\nabla_{\rm disc}G(n,x)|\le C_\delta/L .           \tag{5}
$$
第一式用 $\sup_x G(n,x)=G(n,0)$、时间单调性和点值界。第二式在反射空间中留 $|n|/2$ 步给两端自旋，其内积上界为 $G(\lfloor |n|/2\rfloor,0)$。余下热因子乘一个 $1-P$ 或 $1-e^{ip_j}$ 后由谱锥至多花 $C/|n|$。全部一步差分均可这样估计。

因此除去指数小概率的宏观时间偏差后，可将随机位置换成其均值取整，平均误差至多 $C_\delta L^{-1/2}$。按 (5)，在固定时间余量内，对缩放后二点核作分段线性延拓得到一致有界等度连续的一族。三个配对的格点和分别与各自的连续积分相差 $o_\delta(1)$，这里 $o_\delta$ 表固定 $\delta$、$L\to\infty$。而三个积分完全相同，因为同一个连续截断按变形后的时间取，且 $f^{a,b}$ 正是 $F_{a,b}$ 对原窗密度的推前。最后令 $\delta\downarrow0$，即证 (3)。

由 (3)，实参数上的极限为 $\mathcal C_f(a,b)$。在 (1) 的凸域中逐个取相交的有界凸子域，含公共实内点，局部有界全纯族的任何极限都由实开集上的值唯一确定。不同的 $B$ 因而给出相同延拓，穷竭即证 (1)。

## 同时取多个读数

若在各宏观时间段分别使用不同的 $f$，上述证明仍然把总和视为一个测试。对单纯的时间伸缩 $b=0$，可在每个时间段取任意正伸缩率，延拓到每一伸缩率实部为正的乘积域。为避免分段端点，可先在一小段内光滑过渡，插值斜率仍保持 (1)。对实参数，$L^2$ 误差由 (4) 及平滑窗的有界性趋零，故全纯延拓也由正规族传递。对分段有界的紧支推前密度，$\Phi$ 按同一二阶极限解释。此处允许在相邻段给不同的变形速度，空间坐标的实际位移在段端仍须连续。
