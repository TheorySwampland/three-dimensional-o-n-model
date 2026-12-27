# 球面热核的角导数比

研究推导，待复核。令 $d\ge2$，在 $S^{d-1}$ 上用 $\Delta$ 作热生成元。记 $x=\cos\theta$，$k_t(x)$ 为相对均匀概率的热核。置
$$
           f_t(x)=\partial_x\log k_t(x),\qquad
           H_t(\theta)=\sin\theta\, f_t(\cos\theta).
$$
下标 $t$ 是时间。由[升维导数](escape.md#收缩及正展开)，$f_t$ 在闭区间严格正。

## 结论

每个 $H_t$ 在 $[0,\pi]$ 上凹。对 $0<t<u$，
$$
        \boxed{\quad
         0<\frac{H_u(\theta)}{H_t(\theta)}\le1,\qquad
         \frac{H_u(\theta)}{H_t(\theta)}
                      \text{ 随 }\theta\text{ 不增}.
                     \quad}                                        \tag{1}
$$
端点取连续值。等价的导数次序为 $\partial_x\log f_t(x)$ 随 $t$ 不减。以下证明只用一维热方程和球面上的光滑性。起点取一份热核的高次幂，可避免比较两条有不同奇点的初值。

## 凹性沿热演化

从严格正光滑带状核 $K(x)$ 出发，记演化中
$$
       H=-\partial_\theta\log K,\qquad
           b=(d-2)\cot\theta .
$$
直接计算
$$
             \partial_t H=H''+bH'+b'H-2HH' .                        \tag{2}
$$
撇号指 $\theta$ 导数。两个端点 $H=H''=0$。若初值 $H\ge0$，则全程非负。确实 $H/\sin\theta=\partial_x\log K$，而
$$
         \partial_x(e^{t\Delta_d}K)
                =e^{-(d-1)t}e^{t\Delta_{d+2}}(\partial_x K)
$$
由球面带状生成元 $(1-x^2)\partial_x^2-(d-1)x\partial_x$ 微分得出。这也给非常数初值在正时间的严格正性。

若 $H$ 初值凹，令 $w=H''$，则
$$
      \partial_t w=w''+(b-2H)w'+(3b'-6H')w+3b''H'+b'''H .
$$
记 $M=\max(0,\max_\theta w)$。由两端值为零分别积分，得到
$$
        H'\le H/\theta+M\theta/2,\qquad
        H'\ge-H/(\pi-\theta)-M(\pi-\theta)/2 .
$$
写 $a=\min(\theta,\pi-\theta)$，则
$$
 \begin{aligned}
   3b'' H'+b''' H
     &=2(d-2)\csc^2\theta
            [3\cot\theta\, H'-(1+3\cot^2\theta)H]\\
     &\le 3(d-2)\csc^2\theta\,M .
 \end{aligned}
$$
这里用 $a\cot a\le1$ 及 $3\cot a/a\le1+3\cot^2 a$。后式即
$a(1+2\cos^2 a)\ge3\sin a\cos a$，两边之差从零出发，导数为 $4\sin a(\sin a-a\cos a)\ge0$。若 $M>0$，在其内点极大处上界的末项正好被 $3b'w$ 抵消。因此 $M$ 在正值区间满足上导数界 $D^+M\le6\|H'\|_\infty M$。每段有限时间上右侧系数有界，初始 $M=0$ 遂全程为零。这一步保留了靠近两极的负势。

从 $K=e^{Jx}$ 开始，初值 $H=J\sin\theta$ 满足条件。先归一化，令 $J\to\infty$，初始概率趋于极点质量。固定正时间后带状热核及全部角导数均收敛，故 $H_t$ 凹。

## 两个解同时演化

取 $a>0$ 及 $L>1$，分别从 $k_a$ 和 $(k_a)^L$ 开始作相同时间的热演化，记相应负对数角导数为 $U,H$。后者初值为 $L H_a$，故 $H''\le0$。比值 $v=U/H$ 初始等于 $1/L$。由 (2) 有
$$
  \partial_t v = v''+(2H'/H+b-2vH)v'+2v(1-v)H' .                   \tag{3}
$$
由于两解除以 $\sin\theta$ 都是正的光滑带状函数，$v$ 光滑，$v'$ 在两端为零。最大值原理给 $0<v\le1$。具体在端点，前两项中 $v''+(2H'/H+b)v'$ 的连续值为 $(d+1)v''$，故极大点仍可取非正。反应项在一处消失，有限时段系数有界。

置 $z=v'$，微分 (3) 得
$$
   \partial_t z = z''+(2H'/H+b-2vH)z'
       +[(2H'/H+b-2vH)'+2(1-2v)H']z+2v(1-v)H''.
$$
末项非正。方括号有有限上界，因为 $(\log H)''\le0,\ b'\le0$，其余函数在有限时段直到两极都光滑。$z$ 初始和边界为零，若最大值严格正只在内部达到，故 $z\le0$。

最后归一化 $(k_a)^L$ 后令 $L\to\infty$，由 $k_a$ 严格递增，初始概率弱收敛到极点质量。固定正时间 $t$ 后两解分别给 $H_{t+a},H_t$，代入 (3) 的比较即得 (1)。

## 每一点的时间参数

对固定 $-1<x<1$，$f_t(x)$ 随时间从无穷严格降到零。单调来自 (1)，严格性由正时间解析及大时间渐近 $f_t(x)\sim d e^{-(d-1)t}$ 得到。若小时间沿一列有界，则 $H_t$ 在该内角有界，由非负凹性及端点为零知其在整个区间一致有界。于是 $k_t$ 的最大最小比有界，与弱收敛到极点矛盾。闭区间端点同样可用凹性给出的端点斜率模下界。特别 $\partial_x\log f_t$ 随时间不减且在大时间趋于零，故 $f_t$ 对 $x$ 不增。
