# 真面预测只需每点一枚过原点的符号

**研究推导，待复核。** 在[一枚半空间比特](bit.md)中去掉全部门槛，仍可复原全部颜色。这里不再模拟一份全色高斯，而用[标记路的转向损失](turn.md)处理每个位置只有一个方向的二次惩罚。取此处的带宽时，每点只读一个预定实方向上的符号。多质量分支中，若把读数限制到总次数至多二的任意符号多项式，仍然缺少一份固定的预测方差。

## 结论

三维零场最近邻单位球面模型，固定有限整数 $N\ge3$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。用[真面薄带](../onset/noisy.md#平方误差及导数)的 W、宽二荷纪录和非负单层窗 $f$。记 $q_i=\sqrt2 s_i,\ U=\sum_i f_i q_i$ 为全部颜色，$m=\mathbb E[U\mid s_P]$，$P$ 为零层。设
$$
             S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\},
                       \qquad d\to\infty,\qquad d=o(R).
$$
给每处独立均匀轴 $u_i\in\mathbb S^{N-1}$，所有轴与自旋独立。只观察
$$
                 \mathcal D=\sigma\big(u_i,\operatorname{sgn}(u_i\cdot q_i):
                                                 i\in S\big).
$$
存在 $c,C,t_0>0$，对所有 $0<t\le t_0$ 有
$$
 \boxed{\quad
       \mathbb E|\mathbb E[U\mid\mathcal D]-m|^2
           \le C\big(d/R+1/M+e^{-ctd}+(|S|t^4)^{1/2}\big).
          \quad}                                                    \tag{1}
$$
这里 $t$ 是用于证明的参数，实际所读的符号不含 $t$。例如 $d=\lfloor R/\log R\rfloor,\ M=\log R,\ t=(\log R)^2/R$ 时误差趋于零。

在这种选列上，按独立轴抽得的表，其固定以后相对于自旋的误差依概率趋零。因此对每组预定的有限多个窗可同时取确定的方向表。若有多质量，给定任何这样一份确定表，令 $m_D^a$ 为第 $a$ 色在这些符号上的预测，则
$$
         \liminf_R\inf_{\deg P\le2}
            \mathbb E|m_D^a-P|^2\ge\mathcal B-\mathcal L>0.         \tag{2}
$$
$P$ 遍历全部符号的实多项式。常数和二次项为偶，不能改善奇预测；一次项由[任意单点读数的线性上界](bit.md#一次预测仍然不够)控制。故只须证 (1)。

## 用一枚符号模拟光滑的奇核

设 $x$ 为任意单位向量，$u$ 均匀于单位球面，测度写成 $d\sigma$。给出 $u$ 和 $\operatorname{sgn}(u\cdot x)$。若 $a$ 为充分小正数，存在不依赖 $x$ 的概率核输出另一根单位列 $w$，使
$$
                d\Pr(w\mid x)=[1+\tanh(a w\cdot x)]\,d\sigma(w).
                                                                    \tag{3}
$$

确实，置 $\rho=x\cdot w$。对 $k\ge0$ 有
$$
   \frac d{d\rho}\int\operatorname{sgn}(u\cdot x)(u\cdot w)^{2k+1}
                          d\sigma(u)=c_{N,k}(1-\rho^2)^k,\qquad
    c_{N,k}=\frac{\sqrt{2/\pi}(2k+1)!!}{\mathbb E |G|^{2k+1}},
                                                                    \tag{4}
$$
$G$ 为 $N$ 维标准高斯。为证，把 $u$ 写成 $G/|G|$，利用半径独立。两个投影 $(G\cdot x,G\cdot w)$ 是相关系数 $\rho$ 的标准正态对，其密度关于 $\rho$ 的导数等于两个坐标的混合导数。分部积分时符号导数只在零点付两倍密度，另一坐标给出 $(2k+1)$ 倍条件 $2k$ 次矩，该条件方差是 $1-\rho^2$。这就得 (4)，端点按连续性理解。

由 Gamma 比 $c_{N,k}^{-1}$ 至多按 $k+1$ 的固定幂增长。对 $|z|\le2$，$a/\cosh^2(a\sqrt{1-z})$ 在 $a$ 充分小时为单值全纯函数，模至多 $C a$。写其幂级数为 $\sum_k c_{N,k} b_k z^k$。则 $\sum_k|b_k|\le C_N a$，对 $a$ 足够小此和不超过一。以给出的符号 $\xi$ 设置
$$
      d\Pr(w\mid u,\xi)=
           \left[1+\xi\sum_{k\ge0}b_k (u\cdot w)^{2k+1}\right]d\sigma(w).
$$
这是概率测度，因括号非负，且非恒定部分为奇函数。按 (4) 平均，用 $\rho=0$ 时奇部为零即得 (3)。

## 一份具有二次惩罚的替代报告

取 $a=\sqrt{2t}$，$x=s_i$，按 (3) 在各点独立作概率核。所得 $w_i$ 给定自旋后有密度
$$
             p_i=\frac{e^{z_i}}{\cosh z_i},
                 \qquad z_i=\sqrt t\,w_i\cdot q_i .
$$
与下式比较，
$$
        p_i^*=\frac{1}{l_t(1)}e^{z_i-(1-t)z_i^2/2},\qquad
       l_t(r)=\int \cosh(\sqrt{2tr}\,w_1)
                      e^{-(1-t)tr w_1^2}\,d\sigma(w)
                         \quad (0\le r\le1).
$$
其中 $w_1$ 指一根单位列的第一分量。$l_t(1)$ 与真实自旋无关。对所有方向有
$$
    |l_t(r)-1|\le C t^2,\qquad
       l_t(1-T)/l_t(1)\le1\quad (0\le T\le1),
         \qquad |p_i/p_i^*-1|\le C t^2 .                           \tag{5}
$$
第一、三项用 $\cosh z\,e^{-z^2/2}=1+O(z^4)$ 即可。中项正是保留系数 $1-t$ 的理由。在 $0\le z\le\sqrt{2t}$ 上，$\tanh z-(1-t)z\ge tz-z^3/3\ge0$，故 $\cosh z\,e^{-(1-t)z^2/2}$ 在此区间不减。

以 $\mathbb E_*$ 表在原自旋和独立替代通道下的平均。替代通道的后验正好是给定实场和二次惩罚的原图，$h_i=\sqrt t\,w_i$，$B_i=(1-t)t\,w_iw_i^\top$。在带外两者为零。令 $U'$ 为镜像单层窗。则有
$$
      \mathbb E_*\|\operatorname{Cov}_*(U,U'\mid w)\|_{\rm op}
                            \le C(e^{-ctd}+1/M).                    \tag{6}
$$

确实按[转向上界 (2)](turn.md#路上的轴)再乘替代报告的密度，后验的配分分母消去。固定每条普通桥 $\gamma$，在末图自旋上再读 $w$，但此时信号有剩余半径。给定余图自旋后，各处独立，其未归一质量为 $l_t(1-T_i^\gamma)/l_t(1)\le1$。这一步对路径的每次出入和访问集合的大小都一致，不需要另估总占时。各处归一以后的方向密度相对于均匀方向有固定正下界，因为信号模长有界。

对留盒步列，取[穿带的互不交小组](scalar.md#复原与线性预测)，每组为沿去回返路径连续的 $N$ 个位置，共至少 $\lfloor 2d/N\rfloor$ 组。在每组中，所有方向分别落在标准正交基各自的充分小邻域的条件概率至少为 $c_N>0$，此时该组 $B_i$ 之和的最小特征值至少 $c_N t$。给定步列、实际时间和余图自旋，逐组用[角度的点态比较](scalar.md#一小组角度)，再按独立方向平均，每组至少支付
$$
       1-c_N\left(1-\exp(-c_N t\min_{i\in D}T_i^\gamma)\right)
$$
这个因子，$D$ 为当前组。接着按普通桥的实际时间积分。每组全部访问点的时间都超过 $1/2$ 的条件概率有统一正底，故总量至多 $C e^{-ctd}$。出盒部分直接用余图报告质量不超过一和[六面出盒界](../onset/noisy.md#平方误差及导数)。这就证明 (6)。在固定 $R,S$ 上取偶周期热力学极限时，两个通道的后验只读有限边缘，密度有固定图尺度的统一上下界。

## 传回符号

令 $m_+$ 是给定整条无限带真自旋以后 $U$ 的预测。取替代通道的 $G(w)=\mathbb E_*[U\mid w]$。由 (6) 和[薄带误差](../onset/noisy.md#平方误差及导数)，
$$
       \mathbb E_*|G(w)-m_+|^2\le C(d/R+e^{-ctd}+1/M).
$$
右边有统一上界的同时，$\mathbb E_*|G(w)-m_+|^4\le C$，由原窗四阶矩及条件 Jensen 得出。现在换回 (3) 的真实模拟通道。若 $|S|t^4\le1$，由 (5) 和给定自旋后的独立性，
$$
       \mathbb E_*\left|\prod_{i\in S}p_i/p_i^*-1\right|^2
                              \le(1+Ct^4)^{|S|}-1\le C' |S|t^4 .
$$
故用同一个 $G(w)$ 预测 $m_+$ 时二阶误差至多另付 $C\sqrt{|S|t^4}$。而 $w$ 由 $\mathcal D$ 和独立随机数得到，用 $\mathcal D$ 本身的预测误差不会更大。再用 $\mathbb E[U\mid\mathcal D]=\mathbb E[m_+\mid\mathcal D]$ 以及 $\mathbb E|m_+-m|^2\le C d/R$ 即得 (1)。若 $|S|t^4>1$，用原窗二阶矩即可。

为说明这里仍需排除的现象，取 $M,A\to\infty$ 充分慢、$t=A/d$，$d=o(R)$ 且 $d/R^{2/3}\to\infty$。按 (1) 可以在固定过原点的符号表上复原真面预测；若有多质量，(2) 要求其中严格正的一部分二阶范数必须来自三次及更高次数的奇函数。这里未取得对这些读数的统一上界。
