# 不假设流谱上界时的单面磁通下界

**研究推导，待复核。** 在[可见谱的角片参数](visible.md#物理谱测度的条件结论)上，不作其中的 (2) 假设。取 $R=M(c)^{-1}\to\infty$，$v\gg R(\log R)^{3/4}$，$\lambda v^2\ge L_0$。整数化所有格点位置。固定格距真空取[有面对角信息的选择](dual.md#反射空间)。

## 结论

对任意固定 $C_0<\infty$、$\epsilon>0$，有 $a_\epsilon>0$，使所有 $1\le n\le C_0 R$ 都满足
$$
       \boxed{\quad
           R^4 \min(N(n),U(n))\ge
               a_\epsilon\exp\left\{
                   -(4/\pi+\epsilon)\frac nR\log\log R\right\}.
          \quad}                                                   \tag{1}
$$
$N,U$ 是[实际单面真流的正时间二点](signal.md#定理)。因而固定倍率距离至多损失一个对数幂。这个估计是[余弦格点距离下界](../separation/distance.md)在现有齐次软参数上的版本，不能代替一致正的物理谱权估计。

## 从一份固定距离到移动的两片

取[有界角片](patch.md)，中心间距 $\lfloor LR\rfloor$，$L_0\le L\le C_1\log R$，$L_0$ 为固定充分大数。片宽 $\lfloor\delta R\rfloor$，上确界 $K_\delta$ 一致。沿第一空间轴，两片为镜像共轭，故给定形状的正时差配对为正谱矩。固定 $L_0$ 时配对下极限至少 $a e^{-L_0}/L_0$。以片宽刚过处的上界 $K_\delta^2$ 控制割线，用对数凸性向外延长。对每个固定小 $\eta>0$，取 $L_0$ 足够大，得
$$
          \langle A_R B_R\rangle\ge a_\eta e^{-(1+\eta)L}.
$$
若片宽或间距有半格镜面的偏移，先用隔两步的正矩，奇偶相邻的插入也可用同一正一步转移，或从两个邻距的一个更远下界用单调性取回。按[高斯比较](signal.md#只需一个裸单极)用 $L R$ 为尺度，右边仅损失超幂小量。比较只要求沿空间轴的真实间距在该尺度有固定正下界，及两端范数统一有界。这一步不需在半径 $LR$ 的整个大盒内作角律替换。

取 $d=1/2-\eta$，用 $L R$ 为尺度作固定形状空间切口，选 $\delta/L_0$ 充分小，使[真空荷交换子](cone.md#真空局部荷)对两片成立，余量与支撑条件在移动范围一致。对支在 $[-d L,d L]$ 的实偶时间概率窗 $g$，以 $R$ 为谱单位，有
$$
       a_\eta e^{-(1+\eta)L}
          \le C_\eta L^2\left(\int|\widehat g(E)|^2 d\sigma_R(E)\right)^{1/2}
                     +O(R^{-\infty}).                             \tag{2}
$$
与[固定距离 (4)](visible.md#一荷角片给出的真空不等式)相比，此处还保留格点上式，未对 $\sigma_R$ 取极限。

## 取紧支卷积

置 $t=n/R$，$a_t=(1+\eta)t/\pi$。按[均匀窗的有限卷积 (4)](../separation/distance.md#与正时间传播比较的紧支窗)，对任一固定大 $P$ 可取 $J=\lceil C_{\eta,P}\log R\rceil$，使
$$
     \widehat g(E)=\prod_{j=1}^J\operatorname{sinc}(a_t E/j),
       \qquad
     |\widehat g(E)|^2\le C_\eta e^{-tE}+R^{-P}.
$$
这是半宽至多 $a_t(1+\log J)$ 的实偶概率窗。取 $L=L_0+d^{-1}a_t(1+\log J)$，适用 (2)。$\sigma_R$ 的有限能量总质量至多 $C R^4$，由[角流板界](dual.md#一步隔开的无界读数)。故
$$
       R^4 N(n+1)\ge
             a_\eta' L^{-4} e^{-2(1+\eta)L}-O(R^{4-P}).
$$
取 $P$ 充分大，再取 $\eta$ 充分小；$L^{-4}$ 的费用可由任意小的指数系数和常数支付，因为 $L\le C_\eta(1+t\log\log R)$。这证明 (1) 的法向项。对切向，按[保留横向动量的比较 (5)](visible.md#切向谱不能丢掉下端)，在全部有限正能量上 $\sigma_R\le C\tau_R$，且无零能原子。所以
$$
                  N(n+1)\le C U(n)\qquad(n\ge1).
$$
这也解释了法向证明为何保留多一步。该推导只在 $n\le C_0 R$ 保持所示对数幂，未给无穷距离上同样的前因子。
