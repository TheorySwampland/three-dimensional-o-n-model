# 只在磁热轨道上消去周期变化

**条件定理，研究推导待复核。** 取[一次离散收缩](period.md)的所有条件，包括末节的紧时间段图界。则有全阶磁共形。特别，W、二进压强前缀均值有界及[角向弱交换子有有限相对界](../weakform/operator.md#两个结论)时，只要在某一个 $l\ne0$ 有
$$
                  P_u[Z_l\xi]\le P_u[\xi]
                      \quad(\xi\in\operatorname{Dom}\sqrt{P_u})
$$
就足够。没有要求从零到该时刻之间也有收缩。下文先从质量重数空间中去除周期变化对一枚磁点的影响，再回到物理正平移。

## 一周期的平均

用[上一页](period.md#回到质量空间)的 $A_0,B_0$，在重数空间写
$$
 H=\mathsf M^2/4=A_0+B_0,\quad Q=R^2,\quad
 A=\frac1l\int_0^l Z_t A_0 Z_{-t}\,dt,\quad H'=A+B_0 .
$$
取 $l>0$ 为周期。平均以形式定义，$A$ 与 $A_0$ 一致可比，$Z_t$ 保持 $A$。$B_0$ 强交换于 $A_0$、$A$ 及 $Q$。对 $A$ 的交换因每个 $B_0$ 的谱投影都约化各份平均前的形式，故也约化平均。$H'$ 与 $H$ 一致可比，令 $E=\operatorname{Dom}\sqrt H$。在 $E$ 上差形式 $D=H-H'=A_0-A$ 满足
$$
 \begin{aligned}
    |D(v,w)|&\le C\sqrt{A[v]A[w]},\\
    D(v,e^{-qQ}w)&=D(e^{-qQ}v,w)\qquad(q\ge0).
 \end{aligned}                                                       \tag{1}
$$
第二式按[参照形式的相位比较](uniform.md#参照形式的构造)和[高斯乘子](equivalent.md#参照能量的热算子)取得。具体地 $H$ 和 $Z_t H Z_{-t}$ 的 $Q$ 相位一次、二次系数相同，去掉的 $B_0$ 项与 $Q$ 交换。先在有界半径段，再按共同图域逼近。

## 参照质量上的磁点

在 $H'$ 上有[分裂高斯乘积 (1)](../weakform/active.md#结论)，以 $A,B_0$ 代替两份质量。说明换形式的根据。$S_t^*H' S_t=e^{-2t}H'$，$Z_t^* H' Z_t=A+e^{2t}B_0$。每个 $B_0$ 有界谱带约化 $Q$ 及 $U_t=S_tZ_t$，在该带 $A$ 的图范数与 $H$ 的同阶图范数等价，这里均指平方根的图范数。$U_t$ 使 $A$ 按 $e^{-2t}$ 缩放。由 (1) 的相位证明，$A$ 的弱一次项仍是 $U_t$ 的生成元。故在该带按[参照能量热算子的证明](equivalent.md#参照能量的热算子)取得高斯乘积。该证明关于 $R$ 乘子的交换、热图连续性只需要共同的图域及相位系数，不用删掉 $B_0$ 后的半范数与原半范数一致可比。再按 $B_0$ 截断穷竭即得。

令 $\gamma$ 为第一分量磁点，$\mathcal G$ 为其 $Z_t$ 轨道在 $E^*$ 中的闭线性包，$d=\Delta-1/2$。用内积
$$
          [v,w]=\langle v,e^{-H'}w\rangle .
$$
则[点标签正自伴作用与 Beta 混合](../weakform/beta.md#标签的两个范数)的证明给出
$$
 \begin{aligned}
      &Z_t|_{\mathcal G}=e^{-tG},\qquad G=G^*,\quad 0\le G\le d,
                     \qquad J=d-G,\\
      &\langle v,e^{-tA-bB_0}v\rangle
                  =[v,t^{-J} b^{-G}v]\qquad(t,b>0).
 \end{aligned}                                                       \tag{2}
$$
该证明用物理齐性、磁点 $e^{-qQ}\gamma=\gamma$、高斯乘积和 $H'$ 的两份缩放律，与 $\gamma$ 是否在 $H'$ 的一次约化空间无关。这里不必排除 $G=d$。也可直接将 $H'$ 以 $Z_s$ 共轭，取 $e^{2s}=b/t$，并用齐性得到第二式。

## 带两份热长的高斯乘子

记
$$
         W_{t,b}v=e^{-tA-bB_0}v\qquad(t,b>0,\ v\in\mathcal G).
$$
按 (2)，$U_r W_{t,b}v=W_{e^{2r}t,b}e^{rJ}v$。以 $q_s=\tanh s,\ r_s=-\log\cosh s$，有
$$
         e^{-s(A+Q)}e^{-bB_0}v=W_{q_s,b}e^{r_sJ}v.
$$
在 $E^*$ 中用上节的高斯分解即可，左侧可先按 $B_0$ 截断，再利用 $b>0$ 取极限。对 $s+z$ 分两步，按[磁热轨道比例式 (5)](equivalent.md#磁点的作用和热轨道)的同一消去法，得
$$
           W_{s,b}v=e^{-(1/s-1/t)Q}W_{t,b}(t/s)^Jv
                              \qquad(0<s<t).                         \tag{3}
$$
具体地，在两步公式中去掉共同的 $e^{-q_s A}$，得到
$e^{-q_s Q}W_{q_z,b}v=W_{q_z/(1+q_s q_z),b}(1+q_s q_z)^{-J}v$。
再迭代及作 $U_r$ 伸缩。$J$ 是 $\mathcal G$ 上的有界算子，所有这些等式都只在最后一槽施以它的函数。

给定 $s,b>0$，由 (2) 对时间求导，
$$
       A[W_{t,b}(t/s)^J v]
           =\frac1{2t}\,[v,(t/s)^{2J}J(2t)^{-J}(2b)^{-G}v]
                         \le C_{s,b}t^{d-1}[v,v]\quad(t\ge1).
$$
对 $u\in E$ 将 (3) 代入 $D(u,W_{s,b}v)$，由 (1) 将半径高斯移到第一槽。第一槽的 $E$ 图范数一致有界，第二槽的 $A$ 半范数趋零。因此
$$
                      D(u,W_{s,b}v)=0
                            \qquad(u\in E,\ v\in\mathcal G).         \tag{4}
$$

## 回到真实磁谱

取 $b=s$，则 $W_{s,s}v=e^{-sH'}v$。由 (4)，它也解真实 $H$ 的热方程，故 $e^{-sH}v=e^{-sH'}v$。同样
$$
     e^{-s(H'+Q)}v=W_{q_s,s} e^{r_s J}v
$$
的每一时刻也受 (4) 控制，故它等于 $e^{-s(H+Q)}v$。这两次都可在真实生成元的任意有界谱段上解方程，初值按共同形式域的对偶收敛，见[还原真实质量](equivalent.md#真实质量形式与参照形式的差)。

因此若 $\gamma$ 在 $G>0$ 上的谱质量为零，由[磁点热迹](../weakform/beta.md#结论)有
$$
        \langle\gamma,e^{-s(H+Q)}\gamma\rangle
                                   =(\sinh s)^{-d}[\gamma,\gamma].
$$
于是[正振子低谱判据](oscillator.md#只在一枚磁点上测正振子的谱底)给全阶磁共形。否则，真实质量 $H$ 和 $B_0$ 在 $\gamma$ 上的联合热律等于 $H'$ 和 $B_0$ 的联合热律。确实 $e^{-sH/2}\gamma=e^{-sH'/2}\gamma$，可在两向量之间插入 $e^{-bB_0}$，再用 Laplace 唯一性。按 (2) 的 Gamma 变量分解，以 $e^{-H}$ 读 $B_0/H$，仍是参数 $g,d-g$ 的 Beta 混合，$G=d$ 时按一处的原子解释。故有
$$
              \Pr(B_0/H\ge1-\epsilon)\ge c\epsilon^d .
$$
与[一次磁信号 (6)](signal.md#模条带中点和余项质量)相同，这条下界也给每个一次质量上的压缩，因为 $B_0/H$ 与真实质量及物理伸缩强交换。

## 只用周期的整数倍切开平移

用[离散分裂](period.md#保留整个群对余项的作用)的物理两个生成元，在此改写为 $D_{\rm phys},E_{\rm phys}$。取 $\rho=e^{2l}>1$，整数 $m\to\infty$，
$$
       \epsilon=(\rho-1)\rho^{-m},\qquad n=\lfloor1/\epsilon\rfloor,
       \qquad A_j=\exp i\big((1+j\epsilon)D_{\rm phys}
                                  +\rho^j E_{\rm phys}-p\big).
$$
第 $j$ 步取 $t_j=-(m+j-1)l$。由周期性，
$$
 \begin{aligned}
   A_{j-1}^*A_j &= Z_{t_j} e^{i\epsilon P_u} Z_{-t_j},\\
   Z_{-t_j}A_{j-1}^*Z_{t_j}
       &=\exp i\big(p-(1+(j-1)\epsilon)D_{\rm phys}
                                   -\epsilon E_{\rm phys}/(\rho-1)\big).
 \end{aligned}
$$
在[一次磁信号](signal.md)里，余项系数变成 $\epsilon/(\rho-1)$ 只改常数。$P_u$ 的 $Q$ 对面二次矩、等时窗和模推进不变，(4) 所用热核中的 $H_{\rm r}$ 改为 $E_{\rm phys}/(\rho-1)$，在给下界的固定动量段仍有正常数。于是[横向逐窗比较](row.md#一步中用多个不相容的试验)仍给 $\epsilon^{-1+3d}\lesssim\log^2(1/\epsilon)$，矛盾。得全阶磁共形。
