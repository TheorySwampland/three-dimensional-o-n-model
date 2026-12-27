# 用同尺度的立方体方差截断能量壳

研究推导，待复核。三维零场、固定有限 $N\ge2$，逆温在正紧集内的任意可和点。沿用[两份平方和](sum.md)的 $b_t$，取 $\sigma=4$，及[能量跨越](../thresholdshell/escape.md)的立方体能量 $U_x$ 和
$$
        V_l=l^{-3}\operatorname{Var}\sum_{x\in[0,l)^3}U_x,\qquad
                    P_l=p''-V_l\ge0,\qquad l\ge2 .
$$
则
$$
    \boxed{\qquad
       \sum_{t=2^j,\ j\ge0} \min(1,(t/l)^4)b_t^2
                       \lesssim P_l+l^{-2}.
          \qquad}                                                    \tag{1}
$$
这里 $l$ 为任意整数。特别在 $t\ge l$ 上可直接扣去 $V_l$。以下用乘积 Fejér 核在三个方向上同时落到较远频率的概率。

## 各频率的下降

写 $\mathcal S$ 为 $U$ 的中心化谱密度，$\mathcal S(0)=p''$。由[转移和谱档下降](../targetclock/energy.md#保留平方和的逐点估计)，$\mathcal S$ 逐坐标随绝对值增大而不增。$V_l$ 是它在三维乘积概率下的平均，每个坐标的密度相对于 $dk/(2\pi)$ 为
$$
           F_l(k)=\frac{\sin^2(l k/2)}{l\sin^2(k/2)}.
$$
设 $A(q)$ 为 $\mathcal S$ 在 $[-C_1q,C_1q]^3$ 上的平均，$C_1$ 为上述谱档估计给的固定常数。对充分小的固定 $q_*>0$ 和一切 $q\le q_*$ 有
$$
                 p''-A(2q)\lesssim(1+lq)^3 P_l .                  \tag{2}
$$
确实，令 $a=2C_1q\le\pi/8$，每个坐标落到 $|k|\ge a$ 的概率至少 $c/(1+la)$。若 $la\ge1$，在 $[a,3a]$ 上分母至多 $C l a^2$，分子积分至少 $c a$，因 $\sin^2$ 在长度至少一的任意区间上平均有一致正下界。若 $la<1$，用 $[1/l,3/l]$。三个坐标同时满足条件时 $p''-\mathcal S(k)$ 至少是小盒上的平均下降。由非负性即得 (2)。

## 回到预测

沿第一轴从时间一层开始的实能量正测度记为 $\nu$。充分小的二进 $q$ 上有
$$
         q^{-3}\nu\{q/2\le1-e^{-E}\le q\}
                 \lesssim A(q)-A(2q).
$$
因此
$$
         \int_{0<E\le1} E^{-3}\min(1,(lE)^{-4})\,d\nu
                               \lesssim P_l+l^{-4}.                \tag{3}
$$
事实上在 $q\le 1/l$ 且 $q\le q_*$ 的二进档望远镜后用 (2)，在 $1/l<q\le q_*$ 的档用 $(lq)^{-4}$ 乘 (2) 并加几何级数。剩下离零固定距离的能量直接用 $\nu$ 的总质量有界。零能无原子。

由[真键预测的标量和无迹分解](../targetclock/energy.md#保留平方和的逐点估计)，未取上包络的整面预测二范数平方在距离 $u$ 至多
$$
                 C u^{-5}+ C\int e^{-c u E}\,d\nu
$$
于充分大 $u$。乘以 $u^3\min(1,(u/l)^4)$ 按二进求和。第一项至多 $C l^{-2}$。第二项在 $E\le1$ 上由 (3) 控制，因 $\sum_u u^k e^{-cuE}\lesssim_k E^{-k}$ 对 $k=3,7$ 均成立，$E>1$ 的大能量仅付 $C l^{-4}$。有限小尺度及 $B$ 定义中的初值也只付 $C l^{-4}$。最后从 $u$ 到 $t\ge u$ 取加权上确界并乘 $t^3$ 后，平方费用的卷积因子至多 $C(u/t)^{2\sigma-3}=C(u/t)^5$，新权比至多 $(t/u)^4$。求和即证 (1)。

## 扣除近处涨落后的全格响应

令
$$
       h_l=P_l+l^{-2}+H X_l/s,\qquad H=1+p'',\quad s=\sum_xG(x).
$$
由[绝对和 (2)](sum.md#可和点的全格真键响应)，$t<l$ 的壳共付 $C f_d\sqrt{H X_l}$，其余由 (1) 共付 $C f_d\sqrt{s(P_l+l^{-2})}$。因此
$$
     \boxed{\qquad
         T(x)\lesssim f_d\sqrt{s h_l},\qquad
            \sum_{x\in Q_D}T(x)^2\lesssim X_D s h_l .
          \qquad}                                                    \tag{4}
$$
允许 $D=\infty$。这个 $h_l$ 与[较早的跨越界](../thresholdshell/escape.md)定义有别。由[红外盒和界](../response/ratio.md#三个同尺度量) $X_l\lesssim l^2$，在 $l^3\le s$ 时 $h_l\lesssim p''-V_l+H/l$，且 (4) 没有对数损失。一般也可按原式直接使用真实的 $X_l/s$。

## 可和分支上的一次倍增

取[磁化率由 $s_0$ 到 $2s_0$ 的实际跨越](../thresholdshell/escape.md#一次真实跨越)，$I$ 上 $s\in[s_0,2s_0]$，在较大值的端点 $X_R\ge3s_0/2$。则
$$
       \boxed{\quad
          R^{-3/2}\lesssim\int_I\sqrt{h_l}\,d\beta,\qquad
                   R^{-3}\lesssim |I|\int_I h_l\,d\beta .
       \quad}                                                        \tag{5}
$$
事实上由[可和分支内的真实导数](../disorder/slope.md#体极限)及 (4)，
$|\partial_\beta X_R|\lesssim R^{3/2}\sqrt{X_R s h_l}$。沿 $I$ 积分即得。这里也可逐温度取 $l$ 的下确界。

特别地，设 $\beta_0$ 为任一可和分支的有限端点，$\beta$ 从该分支沿序列趋于 $\beta_0$，$D=|\beta-\beta_0|$。每次从 $s_0=s(\beta)$ 出发，向端点走到首个 $2s_0$，取对应半径 $R$。若 $R\le C_0 D^{-2/3}$，则
$$
   \boxed{\quad
      \liminf_{\rm 序列}\frac1D\int_{[\beta,\beta_0]}p''(u)\,du
              \ \ge\ \limsup_{l\to\infty}V_l(\beta_0)+c C_0^{-3}.
    \quad}                                                          \tag{6}
$$
区间取无向段，端点不计。只需看左边有限的子列，固定 $l$，按[原来的端点论证](../thresholdshell/escape.md#可和分支的任一有限端点)，$s_0\to\infty$，$V_l$ 连续。用 $X_l/s\le C l^2/s_0$ 于 $I$，把 (5) 右端用整个端点段上的非负量积分放大，再除以 $D^2$。先沿实现下极限的子列取极限，再令 $l$ 沿实现上极限的子列趋于无穷，即得 (6)。尚未证明该半径增长上界或该侧比热与端点方差的匹配。
