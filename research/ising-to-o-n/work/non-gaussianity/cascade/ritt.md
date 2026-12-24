# 斜面上的三个转移与八阶差分

**研究推导，待复核。** 使用[零场斜面条件](angle.md)的模型和记号。把任意斜率的预测问题放到同一张格面上的三个 Markov 算子。只需在一块正测度的小斜率集合上证明这三个算子的 Ritt 估计。这里给出归约，未证非坐标斜率上的算子估计。

## 同一张斜格面

固定 $0<s<\sigma/4$，写 $\ell(i)=i_1-s i_2$，$\mathcal P_c=\sigma(s_i:\ell(i)\le c)$。取一枚满足[斜格面 Markov 性](markov.md#结论)的截距 $b_0\in[0,1)$。记
$$
       \Sigma=\{i:b_0-1<\ell(i)\le b_0\}
              =\{(\lfloor b_0+s y\rfloor,y,w): y,w\in\mathbb Z\}.
$$
每条最近邻边的 $\ell$ 增量至多一，所以 $\Sigma$ 隔开 $\{\ell\le b_0-1\}$ 和 $\{\ell>b_0\}$。在 $\mathcal K=L^2(\sigma(s_i:i\in\Sigma))$ 上，对 $\ell(v)\ge0$ 置
$$
              P_v f=\mathbb E_\mu[\tau_v f\mid\mathcal P_{b_0}],
                        \qquad \tau_v q_i=q_{i+v}.
$$
它的值仍在 $\mathcal K$。事实上平移以后的各读数中，凡已在给定半空间者都落在 $\Sigma$，余下部分只用 $\{\ell>b_0\}$，按该层的 Markov 性即可。

这些算子是保持常数的二阶收缩，且
$$
                      P_vP_w=P_{v+w}\qquad
                   (\ell(v),\ell(w)\ge0).
$$
确实平移 $v$ 后，内层条件期望是对 $\mathcal P_{b_0+\ell(v)}$ 的投影，再对 $\mathcal P_{b_0}$ 给定即可。无理斜率也成立，不用平行方向的有限周期。

## 算子条件

取
$$
              v_1=e_1,\qquad v_2=e_1-e_2,\qquad v_3=e_1+e_3 .
$$
设在所取斜率有
$$
     \boxed{\qquad
             \sup_{m\ge1}m\,\|(I-P_{v_i})P_{v_i}^m\|_{\mathcal K\to\mathcal K}
                             \le C_s,\qquad i=1,2,3 .
               \qquad}                                             \tag{1}
$$
则有
$$
       \|\mathbb E_\mu[(L^4q)_0\mid\mathcal P_{-d}]\|_2
                                \le C_s' d^{-8}B_d\qquad(d\ge4).     \tag{2}
$$
负斜率可由反射代换。常数没有对 $s$ 的正则性要求。若在任意小固定范围的一块正测度集合上有 (1)，则[同一切线](tangent.md#正测度的集合)和[斜面条件](angle.md#一个原图的充分条件)给相应二荷纪录上的开关亏损正下界。

**先取单点的正确尺度。** 记
$$
       U(d)=\|\mathbb E_\mu[q_0\mid\mathcal P_{b_0-d}]\|_2
                        =\|P_{e_1}^{\,d} q_0\|_2 ,
                         \qquad d\in\mathbb N .
$$
对任意 $\ell(w)\ge0$，$q_w$ 在 $\mathcal P_{b_0}$ 的投影是 $P_w q_0$。在 $\ell(w)\ge d/2$ 时它的二阶范数至多 $U(\lfloor d/2\rfloor)$，由更近的半空间包含所给资料及平移不变性。对 $q_{de_1}$ 作最多八次步长为 $v_i$ 的前向混合差分，先允许中心平移不超过 $d/8$。取 $m=\lfloor d/100\rfloor$，对每次差分从总平移中提取一份 $P_{v_i}^m$。剩余平移的 $\ell$ 仍至少 $d/2$。故对于 $d$ 充分大，$k$ 次差分的预测范数至多
$$
                         (C_s''/d)^k U(\lfloor d/2\rfloor),
                           \qquad 1\le k\le8 .                     \tag{3}
$$
负向步可先把起点平移一步。每个坐标方向的一步都是至多两步上述正负向步的拼接，差分由望远镜拆开，因而 (3) 也适用于坐标混合差分，允许固定倍数的常数。

对 $q_{de_1}$ 在半径 $\lfloor c d\rfloor$ 作立方体平均，$c<1/32$。原点与平均的预测差，按 (3) 的一次式沿路径求和，是 $O(C_s'' c U(\lfloor d/2\rfloor))$。平均本身的二范数至多 $C_c B_d$，由无迹张量二点与二荷核成比例、该核非负及盒内计数。故先取 $c$ 充分小，使
$$
                    U(d)\le C_c B_d+10^{-2} U(\lfloor d/2\rfloor).
$$
由 $B_d$ 的定义，$B_{\lfloor d/2\rfloor}\le 3^{3/2}B_d$，有限小 $d$ 的 $B_d$ 非零。归纳得 $U(d)\lesssim_s B_d$。最后在 (3) 中以八次格差展开 $L^4$，再用 $\mathcal P_{-d}\subseteq\mathcal P_{b_0-d}$ 即得 (2)。

## 坐标斜率和台阶

当 $s=0$，三个算子分别是普通整层转移 $A$ 与它乘一个切向单位平移。由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，$\lambda=e^{-E+\mathrm i p}$ 满足 $|1-\lambda|\lesssim\min(1,E)$，故有 (1)。这里可用[整层 Markov 性](../../ising-ii/plane.md)把反射空间与真实整层上的二阶空间等同。

当 $0<s<1/2$，从 $\Sigma$ 到 $\Sigma+e_1$ 的跨层边作用，若两层的自旋记为 $u_{y,w},v_{y,w}$，则为
$$
      \beta_*\sum_{y,w}\left[
          u_{y,w}\cdot v_{y,w}
          +\mathbf1_{\{\lfloor b_0+s(y+1)\rfloor>\lfloor b_0+sy\rfloor\}}
                                      u_{y+1,w}\cdot v_{y,w}\right].
$$
跳边互不相邻，但后一项有方向。这里列的是局部作用，整张无限层不需写成相对乘积先验的密度。由条件期望得到二阶收缩并不自动给出 (1)。
