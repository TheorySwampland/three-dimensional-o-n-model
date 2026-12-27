# 推进平均后的真实二重交换

**研究推导，待复核。** 用[相反零向旋转](opposite.md)的任一磁聚点、$N,F_f,\mathcal D_0$。以 $V_t=e^{itK}$ 表右楔推进，$J$ 是右楔模共轭。这里把上一页改变一槽的弱延拓换成物理空间中由自伴生成元及其负阶图定义的读数。两侧可以使用相同的向量。

## 试验空间

对右楔光滑局域制备 $A$，取
$$
                \eta=V(G)A\Omega,\qquad
                    V(G)=\int_{\mathbb R}G(t)V_t\,dt .
$$
$G$ 可取 $e^{-\alpha t^2+b t}$ 的有限复线性组合，$\alpha>0,\ b\in\mathbb C$。以 $\mathcal C$ 表所得向量的线性张成。左楔同样给出 $\mathcal C$。事实上 $J A^* J$ 是左楔光滑局域制备，其真空向量为 $e^{-\pi K}A\Omega$，可将 $e^{\pi K}$ 吸收入 $V(G)$ 的 Fourier 乘子。对应的 $G$ 只作虚平移，仍是允许的高斯。反向同理。

$\mathcal C$ 在原空间稠密，且其中每个向量属于庞加莱群的全部有限阶导数域，任一导数后仍有 $p,H,Q$ 各自的全部幂矩。确实固定群导数推过 $V_t$ 只付 $e^{C|t|}$，平移及 $Q$ 按齐次性搬动，用[楔内高矩](moment.md)即可。特别在 $\xi\in\mathcal C$ 上有
$$
                    P_g\xi\in\mathcal D_0
$$
对实光滑紧支 $g$ 及 $g(y)=y^2$ 成立，见[图上的差商 (7)](opposite.md#图范数中的一次导数)，还可多乘任意固定的 $p$ 权。

## 一槽图界

若实 $f\in C_c^\infty$，$\eta\in\mathcal C$，则
$$
      \boxed{\quad
            |\langle Nw,P_f\eta\rangle|
                               \le C_{f,\eta}\|w\|_{\mathcal D_0}
           \quad(w\in\operatorname{Dom}N\cap\mathcal D_0).
            \quad}                                                  \tag{1}
$$
所以 $NP_f\eta$ 作为 $\mathcal D_0$ 的连续反线性泛函存在，约定写作 $\langle w,NP_f\eta\rangle$。更具体地，由 $N$ 与 $H$ 强交换，在非负整数 $m$ 足够大时，
$$
              (1+p)^{-m}(1+H)^{-1/2} P_f\eta\in\operatorname{Dom}N .
                                                                    \tag{2}
$$
这里按所写顺序平滑，没有假设 $N$ 与 $p$ 交换。

先取 $w=B\Omega$ 为左楔光滑局域制备。由于 $V_t N V_{-t}=e^t N$ 和 $V_t P_f V_{-t}=e^{-t}P_f$，形式 $F_f$ 在共同推进下不变，于是
$$
                 F_f(w,V(G)A\Omega)=F_f(V(G)^*w,A\Omega).
$$
在右端用[一槽界 (3)](opposite.md#结论)。左楔的 Tomita 算子是 $S'=J e^{\pi K}$，$J$ 保持 $p,H$。$V(G)^*$ 及 $e^{\pi K} V(G)^*$ 都是推进的高斯积分，在 $\mathcal D_0$ 上有界，因每个 $V_t$ 的图代价至多 $C e^{C|t|}$。对 $w=B\Omega$，右端等式可先截断实推进积分，再按 (3) 取极限；$S'$ 与实推进群交换。故左端由 $C_{f,\eta}\|w\|_{\mathcal D_0}$ 控制。项 $\langle P_f w,N\eta\rangle$ 单独有同一界，给 (1)。

这样的左楔制备在 $\operatorname{Dom}N\cap\mathcal D_0$ 的交图稠密。先以恒等附近的小群平均使任意输入光滑。对 $N$ 图与平移图同时逼近可先只用 $(N,u,v,y)$ 所生成的子群。为避免 $N$ 的作用改变 $p$ 权而增大所需的 $H$ 幂，先以光滑紧支谱截断 $\chi((p+H)/L)$ 使能量有界。该截断与 $N$ 的交换子为 $\chi'((p+H)/L)$ 乘常数倍 $k/L$，在高带上有界而强趋零。之后群平均在两图中均收敛。固定一个内紧小球，先在 Hilbert 范数中以其内磁酉组合逼近，再以固定的小庞加莱群核平均，核及有限阶导数给出从原空间到两图的连续性，支撑保持在左楔。这证明所用稠密性。

最后记 $W_m=(1+p)^{-m}(1+H)^{-1/2}$，取 $m\ge4$。$W_m$ 从原空间到 $\mathcal D_0$ 有界，且 $[N,W_m]$ 有界，因 $|k|\le2\sqrt{pH}$。将 $w=W_m v$ 代入 (1)，对 $v\in\operatorname{Dom}N$ 即得 (2)。

## 不带楔方向的交换式

若 $\xi,\eta\in\mathcal C$，实 $f$ 紧支光滑，实 $g$ 紧支光滑或 $g=y^2$，则
$$
 \boxed{\begin{split}
    &-\langle N\xi,P_f P_g\eta\rangle
      -\langle P_f P_g\xi,N\eta\rangle\\
    &\qquad+\langle N P_f\xi,P_g\eta\rangle
                  +\langle P_g\xi,N P_f\eta\rangle
                        =\langle\xi,P_{\mathcal B(f,g)}\eta\rangle .
 \end{split}}                                                       \tag{3}
$$
中间两项用 (1) 的对偶。注意第二个交叉项也把 $N$ 留在 $P_f$ 的一端，即使 $g$ 是抛物线也有意义。这是 $-[[N,P_f],P_g]$。对 $\xi=\eta$ 读为两个实部之差的两倍。

证明中分别将 $\xi,\eta$ 写成左、右楔高斯平均，差商先用[弱二重交换 (2)](opposite.md#结论)。说明怎样取两份平均。若另一槽为固定右楔光滑制备 $A$，则 $F_f(P_g\xi,A\Omega)$ 用左楔图 (3) 连续，因 $P_g\xi$ 可在该图按左楔的差商逼近。该逼近也可对高斯平均逐个 $t$ 作积分。确实对 $p$ 轨道平移，各图代价按齐次性至多 $C e^{C|t|}$，而差商由[相位切开 (8)](opposite.md#图范数中的一次导数)及紧支 $g$ 时的能量界有同类上盖。$S' P_g\xi=-P_g S'\xi$。将另一槽用 $V_r$ 推进时，把共同的 $V_r$ 从 $F_f$ 两端移除，变动槽按 (3) 仍至多付 $C e^{C|r|}$。这一步可先对变动槽取光滑制备逼近。故两端平均的二重积分绝对收敛。将右槽的高斯再移到变动槽，就是
$$
             F_f(V(G)^* P_g\xi,A\Omega) .
$$
按 (1) 的证明，该式恰为 (1) 延拓到 $\mathcal D_0$ 后所给的 $F_f(P_g\xi,\eta)$。另一项同理，用右楔图。展开 $i(F_f(\xi,P_g\eta)-F_f(P_g\xi,\eta))$，得到 (3)。全程没有取丢掉伴随项的单个三重乘积。

还有一个用途。用支在充分小邻域的庞加莱群核平滑后再取宽度趋零的推进高斯，$\mathcal C$ 在任意给定的有限组庞加莱微分的光滑向量拓扑中稠密。但 (1) 的常数可以随高斯宽度变化，所以这里没有将 (3) 外推至所有物理光滑向量。
