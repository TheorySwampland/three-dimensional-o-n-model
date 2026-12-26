# 端角逐对舒张的增量及齐次正场的全频检验

**研究推导，待复核。** 有限铁磁 XY 图，允许平行边，内部相互作用同向。各场标签记为 $i$，强度 $h_i\ge0$，所接格点 $x_i$ 可重合。场项为 $\sum_i h_i\cos(\theta_{x_i}-\alpha_i)$。以 $K_h(x,y)$ 记全部场沿第一轴时的横色二点，置
$$
        w_{ij}=h_i h_j K_h(x_i,x_j),\qquad
        D(\alpha)=-\log[Z(\alpha)/Z(0)],\qquad
        C(\alpha)=\sum_{i<j} w_{ij}(1-\cos(\alpha_i-\alpha_j)).
$$
无需格点几何、临界条件或柱曲率。对任意实角表，
$$
 \boxed{\quad
      C(\alpha)\le D(\alpha)\le
                    \tfrac12\sum_{i<j}w_{ij}(\alpha_i-\alpha_j)^2 .
       \quad}                                                       \tag{1}
$$
右端每点可各加任意 $2\pi$ 整数倍。这个全圆结论由[已有的任意多端弦长界](../../../ising-to-o-n/work/embedding/phase.md)直接得到。本页取一项增量。若把角从 $a$ 沿一条曲线移到 $b$，每对端角的弦长都不减，有
$$
                   D(b)-D(a)\ge C(b)-C(a).                         \tag{2}
$$
曲线只须分段光滑。特别在[同序角导数 (1)](../../../ising-to-o-n/work/xy-cft/charge/pick.md#混合导数)中，导数下界可逐对使用该角差的正弦，不需要统一按整份振幅计。

## 逐路比较

将[纯虚端角的开路微分 (2)](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)改用实相位。普通边的配对不变，开路的两个源端收缩成为 $c_{ij}=\cos(\alpha_i-\alpha_j)$。若 $d\mu_{ij}$ 是全部场对齐时由横色 $x_i$ 到 $x_j$ 的实际开路测度，保留其振幅削弱 $p$，总质量 $K_h(x_i,x_j)$，则
$$
     \frac{d}{dt}D(\alpha(t))
       =-\sum_{i<j} h_i h_j c'_{ij}(t)
              \int\frac{Z_p(\alpha(t))/Z_p(0)}
                        {Z(\alpha(t))/Z(0)}\,d\mu_{ij}.
$$
这只是逐项指定被微分的那条路径。其余开路逐条收缩因子允许为负，求和后是相同实相位的余图配分。该配分为正，余图各普通边和场边的耦合都不超过原值。由[实角 Rayleigh 比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，积分中的比值至少为一。若所有 $c'_{ij}\le0$，即得 (2)。对闭半圆内的代表取 $\alpha(t)=t\alpha$，便有 $D(\alpha)\ge C(\alpha)$。上界对任意角由[相位 Hessian 上界](../shell/gram.md#给定整壳的流窗)及[标签的曲率公式](../../../ising-to-o-n/work/lee/phase/rayleigh.md#标签相位与重定向)直接得到。

更具体地，取 $\alpha$ 的实代表使 $\operatorname{osc}\alpha\le\pi$，若 $(v_i-v_j)(\alpha_i-\alpha_j)\ge0$ 对每一对成立，微分公式直接给
$$
              v\cdot D'(\alpha)\ge\sum_{i<j}
                    w_{ij}(v_i-v_j)\sin(\alpha_i-\alpha_j).
$$
哪怕有某一对端角相差 $\pi$，其余各对的贡献仍逐项保留。

## 一个非零频率

在三维齐次最近邻自由态取任意 $\beta>0,h>0$，令
$$
          V_h(k)=h^2\sum_x K_h(0,x)(1-\cos(k\cdot x)).
$$
按[实扭角代价](helical.md)记恒定格边相位 $k$ 的单位体积代价为 $F_h(k)$。另令 $P_h(t,k)$ 为均匀场的方向改为
$\alpha_x=t\cos(k\cdot x+\phi)$ 后，先对 $\phi$ 作均匀平均的单位体积代价。有限自由盒的角变换、增边和铺盒证明与[极化波](polarization.md#原格的两侧比较)相同。则
$$
 \boxed{\begin{aligned}
      F_h(k)&\ge V_h(k)/2,\\
      \frac{1-\cos(2t)}8 V_h(k)
            &\le P_h(t,k)\le\frac{t^2}4 V_h(k),
                                         && |t|\le\pi/2 .
 \end{aligned}}                                                     \tag{3}
$$
第一式对全部频率成立，第二式的作用是把同一响应从二阶导数换成一次固定幅度的真实转角。事实上恒定边相位可以移到端角 $\alpha_x=k\cdot x$，代入 (1) 即得。正弦波形对任意 $\phi$ 都在闭半圆内，角差至多 $2|t|$，其平方对 $\phi$ 的平均是 $t^2(1-\cos(k\cdot(x-y)))$。用 $(1-\cos v)/v^2$ 在 $[0,\pi]$ 的单调性得到第二式。固定场时[正场一致衰减](../../../ising-to-o-n/work/lee/screen.md#正场统一衰减)允许先按位移截断，再送体积和放开。

特别在 $\beta_\chi$，令 $T=\mathcal T_R$，只要求 $\mathcal T_j\le C_*T$ 对 $R/512\le j\le R$ 成立。由[一个场值和一个频率 (1)](../../../ising-to-o-n/work/large-charge/frequency.md#单点估计)，对充分大的这些 $R$ 和**所有** $h>0$ 有
$$
   R^3\min\{F_h(e_1/R),P_h(1,e_1/R)\}
                          \ge c\min\{T,h^2R^4\}.
$$
因而无界柱纪录会在 $h=\sqrt{T}/R^2$ 给出 $T$ 量级的实际扭角代价下界。这不把该 $h$ 识别成普通磁单位 $H_R$。
