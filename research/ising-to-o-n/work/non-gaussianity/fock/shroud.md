# 奇异余时以前连末图磁响应的总量也消失

**研究推导，待复核。** 用[换两臂](quench.md#单桥上的消失)的三维零场、三四分量、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、向外条件和有效图。假定 $\liminf b/g>0$。单桥 $\nu=\mu^q_{W,f}$、整条桥的末图 $p$、停法 $\sigma$、选集 $D$、$\eta_s=o(1)$、紧盒 $K$ 与该页相同。只在 $sK$ 中计定标时间，记 $r_t=V_p(I_t,f)/e$，定义随机测度
$$
                \mathcal R(U)=\int_{I_t/s\in U}r_t\,dt
                                   \qquad(U\subset K).
$$
在积分中仅把位置除以 $s$，磁腿仍用原格点。

## 不截断接点的响应

对任意固定 $p_0\ge1$，
$$
 \boxed{\qquad
    \mathbb E_\nu\left[
      \int_{\sigma<t<v,\ I_v\in D} r_t\,dt\,dv\right]^{p_0}
                                   \longrightarrow0 .
                       \qquad}                                     \tag{1}
$$
幂次在期望内。尤其由[单臂交换 (2)](graft.md#在新主桥上作一次对偶)，
$$
        \mathbb E_\nu\int_{t>\sigma}
                \frac1{m e}\sum_{j\in D} B_j^p(I_t,f)\,dt\to0 .
                                                                    \tag{2}
$$
这里 $p$ 仍为同一条主桥的末图，包含被积时刻以后的全部扣量。相对于逐时刻依测度收敛，(1) 还排除由极少数紧盒时间上的很大 $r_t$ 给出一份剩余质量。

### 响应的各阶时间总和

有
$$
  \begin{aligned}
    &\sup_s \mathbb E_\nu\mathcal R(K)^h<\infty\quad(h\ge1),\\
    &\lim_{\delta\downarrow0}\limsup_s
          \mathbb E_\nu\int_{|x_1-y_1|<\delta}
                           d\mathcal R(x)d\mathcal R(y)=0 .
  \end{aligned}                                                     \tag{3}
$$
这里与以下的上界均可只读充分大尺度。证明移用[最大生成树 (3)](bottleneck.md#每两处至多两条边)。在边长 $a$ 的格胞中放 $h$ 枚标记。给定单桥后，末图的 $h$ 份 $V_p(i,f)$ 逐位置满足
$$
              \prod_{l=1}^h V_p(i_l,f)
                       \le \left\langle\prod_{l=1}^h Z_{i_l}Z_f\right\rangle_p ,
$$
$Z$ 为含 $\sqrt2$ 的一根实轴。确实先在含 $Z$ 的平面及其补块给出两块平方振幅，平面条件二点递增，故[两块格条件](../saturation/weak/passive.md#一份正实部不等式)允许把各因子放到同一份振幅上。再在平面内给两根轴的平方振幅，重复同一格条件，最后用符号 Ising 的第二 Griffiths 合入 $2h$ 腿矩。这一逐位置比较也适用于两标记带有任意联合筛选时，但筛选只可看已读桥及位置，不可看新抽的振幅。主桥用另外两根实色交替切开。因此每处也是三腿，普通外腿为一枚 $W$ 与 $h+1$ 枚 $f$。证明 (3) 的树界只须给所有 $f$ 分别选离开小弧而互离的方向，仍是固定数目。任两枚编号处至多两条边，树的计费不变。对胞内 $a/J$ 互离位置，按 $a^3$ 归一的每个位置付 $u_i^3=g^{3/2}(s/a)^{3\rho/2}$，另有单份弱腿损失 $C(s/a)^3$。底胞仍保留编号。用 $(m e)^{-h}$ 乘回，因 $b e=d^2g^{3/2}$，分离部分至多为
$$
                      C_{h,J}(a/s)^{h(3-3\rho/2)-3}.
$$
在一座胞上按 $T_iV_p(i,f)$ 的位置权独立抽 $h$ 枚。分离率不足一半则缩小到承载固定比例的子胞，与上述双侧分格同样求和。取 $h$ 足够大、$J$ 再充分大，同一右侧也上控不带分离限制的整胞 $h$ 次矩。因为 $\nu$ 是概率，便有第一式和
$$
              \lim_{\epsilon\downarrow0}\limsup_s
                           \mathbb E_\nu\sup_z\mathcal R(B_\epsilon(z))^2=0 .
$$
最后一句用固定网格的扩大胞覆盖，先以上述大幂对网格求和。故 (3) 次式可以先限于 $|x-y|_\infty\ge\epsilon$。

剩下只取两枚标记，树只有一条边，以共同价格 $\sqrt g$ 作上述估计。在格点 $i,j$ 处，关于格胞体积的二访密度至多
$$
         C\left(1+\frac{V_q(W,i)+V_q(W,j)}{\sqrt g}\right)
                      (1+V_q(i,j)^2/g^2).
$$
在 $|i-j|_\infty\ge\epsilon s,\ |i_1-j_1|<\delta s$ 固定一处后按另一处求和除以 $s^3$，最后括号贡献至多 $C_\epsilon(\delta+1/s)+o(1)$，因为[整行误差 (1)](../frame/array.md#一次付出整张表的二阶范数)在有效尺度极限一致趋零，原核在给定间隔上有界。逐项先保留含 $W$ 的位置，再用 $V_q(W,f)=1$。先送格距和 $\delta$，再撤 $\epsilon$，得 (3)。

## 两枚带权时间

取 $t<u<v$，只限 $I_v\in D,\ \sigma<t$ 及前两枚在高度互离的两小盒。要证这份三刀积分乘 $r_t r_u$ 后趋零。用[末图的两臂比较](prong.md#末图上两条非弱续臂)，在 $p$ 的同窗第四亏损平方根不超过 $l^{-2}$ 时有
$$
         r_t r_u\ \le\
             \frac{4 R_p(I_t,I_u)}{e^2}
                  +\frac{4 V_p(I_t,I_u)}{l^2 e^2}.
$$
确实单腿交错在 $l(z_f+\bar z_f)$ 场下的横向响应至少为零场的一半。固定 $l$ 时例外概率趋零，用 (3) 及紧盒时间高矩舍去。右侧首项按[换两臂 (2)](quench.md#单桥上的消失)趋零。第二项先把 $v$ 积分所得时间限在固定上界内，用[单桥末图的弦 (3)](../axispair/chord.md#旧路后的一根弱桥)给 $O(l^{-2})$。时间截断在左端用 (3) 和高矩去掉。先令 $l$ 趋于无穷，再撤截断。用有限组小盒和 (3) 去掉高度间隔，得到
$$
       \mathbb E_\nu\int_{I_v\in D}
                    \left(\int_{\sigma<t<v} r_t\,dt\right)^2 dv\to0 .
$$
由 Cauchy 先取一次均值，再由 (3) 和总时间高矩插值即得 (1)。

因而对任意固定 $\epsilon>0$，在 $\sigma$ 以后只要还有至少 $\epsilon$ 定标时间落入 $D$，此前从 $\sigma$ 起累计的 $r_t\,dt$ 质量就趋零。这一结论可沿整个时间轴同时用，因 (1) 中外层时间至少贡献 $\epsilon$ 倍该累计量。这里没有把 $r_t$ 换成它在 $t$ 时的条件均值。
