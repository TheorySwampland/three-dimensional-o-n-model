# 在角响应检验中只保留有噪声的过去

**研究推导，待复核。** [旋转筛选](trim.md)的条件可以只用一份两倍剂量的观测，目标侧仍给出无噪声的粗格。对至多对数多个薄层、每层粗格数量与薄层的横向格胞数同阶的过去，这给出全部分量数的无条件版本。过去若包含厚盒中所有微观坐标，仍须另作估计。

## 一份加倍的观测

沿用[条件 (1)–(2)](trim.md#条件和结论)中的 $U,X,V_\gamma,Z_\gamma$。取布朗报告 $dY_t=X\,dt+dB_t$，其中 $B$ 独立于原自旋。定义
$$
  C_{\gamma,t}=\mathbb E[V_\gamma Z_\gamma^{\mathsf T}\mid U,Y_t],
                   \qquad
  K_{\gamma,t}=\mathbb E[V_\gamma V_\gamma^{\mathsf T}\mid U,Y_t].
$$
检验[同页 (1)–(2)](trim.md#条件和结论)时，只要把 $C_\gamma,K_\gamma$ 分别换成 $C_{\gamma,2\tau},K_{\gamma,2\tau}$ 即可。其余条件不变，所得仍为 $\tau$ 剂量及以前的[筛选结论 (3)](trim.md#条件和结论)。事件本身不必使用超过 $\tau$ 剂量的随机种子。

证明如下。按加倍版本计算 $D,E,K$，并以此定义[同页 (4)](trim.md#在后验内作变分)中的 $b$。在 $\tau\le t\le2\tau$，将允许删量改成
$$
            \epsilon=\alpha(t)\,\widehat b(t,Y_t),\qquad
            \widehat b(t,Y_t)=\mathbb E[b\mid Y_t] .
$$
$\widehat b$ 仍为观察鞅。$t<2\tau$ 时它关于 $(t,y)$ 光滑，先给定原图再作高斯卷积即可。所有漂移论证照旧，因冻结参数后的泛函只要求这一份量是鞅。极大式、旋转式对 $t<2\tau$ 用原计算，最后从左边逼近 $2\tau$，只用原图的大阶矩上界。

在[交叉项 (9)–(12)](trim.md#整体转动)中，先给出 $U,Y_t$，故出现的正是 $K_{\gamma,t},C_{\gamma,t}$。它们又是加倍版本在此资料下的条件期望，因为给出 $Y_{2\tau}$ 后的早期路径只是独立布朗桥。于是可以在 $\pi=\pi_{t,Y_t}$ 抽样时连同将来的增量一起抽，每个副本分别读其加倍版本。在将矩阵放入原估计的时刻，只用 $U,Y_t$ 作系数。例如第一交叉项的平方可写成
$$
    \left\|\mathbb E\left[
        h\operatorname{Sym}(U^{\otimes(p-1)}
                   \otimes C_{\gamma,2\tau})\mid Y_t\right]\right\|^2 .
$$
第二交叉项中的平方对加倍版本用条件 Jensen 即可。这里仍然只有两份副本，因所有第三份只用于 $P$ 的 Cauchy。按原证明，[同页 (10)](trim.md#两种交叉项)的 $B_*$ 变成 $\mathbb E[L\widehat b(t,Y_t)]$，与漂移中的量完全相同。至此原来的积分和降到观察时刻的论证适用。

## 可直接覆盖的报告

在[真格点的设置](trim.md#真格点上还缺什么)中，报告信号改为有限个确定方向
$$
             X_\ell=\sum_x d_{\ell x}q_x/\sqrt{Y_R}.
$$
允许这些方向与未来粗格重合，不必正交，系数可有号。设有正尺度 $t_\ell$ 使对 $k\ge2$ 及所有 $\gamma$ 同时有
$$
 \begin{aligned}
       \left\|\sum_x |d_{\ell x}|D_\gamma q_x/\sqrt{Y_R}\right\|_k
              &\le C k^C t_\ell,\\
       \left\|\sum_{\ell,x} t_\ell |d_{\ell x}|
                            D_\gamma q_x/\sqrt{Y_R}\right\|_k
              &\le C k^C j^{0.0001}.                               \tag{1}
 \end{aligned}
$$
假定 $\#\{\ell\}\le j^{C_1}$，其中 $C_1$ 固定。则[旋转筛选 (3)](trim.md#条件和结论)成立，不要求 $N\le4$。

确实甚至可保留无噪声的 $X$。令 $\mathcal D$ 是全部实坐标绝对值，$\mathbb E_*$ 为关于 $\mathcal D$ 的条件期望。对每个 $\gamma$ 写
$$
       V_i^+=\sum_x |c_{ix}|D_\gamma q_x/\sqrt{Y_R},
            \qquad Z_\ell^+=\sum_x |d_{\ell x}|D_\gamma q_x/\sqrt{Y_R},
$$
其中 $c_{ix}$ 是 $U_i$ 的系数。上标只表系数非负。由[给定绝对值后的符号](axisbound.md#整体转动不变的余项)，
$$
    \left|\mathbb E_*[(V_\gamma)_i (Z_\gamma)_\ell]\right|
                             \le M_{i\ell}:=\mathbb E_*[V_i^+ Z_\ell^+] .
$$
把 $\sum_i\sigma_i V_i^+,\ \sum_\ell t_\ell Z_\ell^+$ 分别记为 $A_*,B_*$。定义
$$
 \begin{split}
    D_*&=\max\left\{
       \max_i\frac{\sqrt{\mathbb E_*(V_i^+)^2}}{\sigma_i},\
       \max_\ell\frac{\sqrt{\mathbb E_*(Z_\ell^+)^2}}{t_\ell}\right\},\\
    H_*&=\max\{\sqrt{\mathbb E_*A_*^2},\sqrt{\mathbb E_*B_*^2}\}.
 \end{split}
$$
这些条件矩均先平方再取期望。用 (1) 及[目标层的同一估计](trim.md#真格点上还缺什么)，条件 Jensen 和在 $k+\log(2j)$ 阶作最大值给
$$
       \|D_*\|_k\le C(k+\log(2j))^C,\qquad
                      \|H_*\|_k\le C k^C j^{0.0001}.
$$
以下三个界同时成立，
$$
       M_{i\ell}\le D_*^2\sigma_i t_\ell,\qquad
       \sum_i\sigma_i M_{i\ell}\le H_* D_* t_\ell,\qquad
        \sum_{i,\ell}\sigma_i t_\ell M_{i\ell}\le H_*^2 .
$$
于是
$$
     \sum_{i,\ell}M_{i\ell}^2\le D_*^2 H_*^2,\qquad
             \sum_\ell\left(\sum_i\sigma_i M_{i\ell}\right)^2
                                          \le D_* H_*^3.
$$
再向 $U,X$ 作投影至多使用一次条件 Jensen。对 $\gamma$ 求和，$D$ 和 $E$ 的 $k$ 阶范数均至多为 $C(k+\log(2j))^C j^{0.0003}$。取 $k=j^\xi$，固定充分小的 $\xi>0$，由 Markov 及 Cauchy 得到[所需的加权尾 (2)](trim.md#条件和结论)。

## 一类格胞

若过去也用[目标侧的分层格胞](trim.md#真格点上还缺什么)，取 $t_\ell=n_w^{-e/2}$，则 (1) 逐字同该页最后一节中对 $V_i^+,A_*$ 的估计。具体地，允许每个厚度 $w$ 一份或固定多份层，$\#\{\ell\}$ 在每层至多 $C n_w^{2+3\epsilon_0}$。层数 $O(\log(2j))$，每层的格胞不交，每个格胞有固定个单位方向。这包含按离未来真面的距离作二进分层，再将每层投影到边长 $w n_w^{-\epsilon_0}$ 量级格胞内的固定次数多项式的情况。

对过去的全部逐点坐标，即使 $\rho$ 接近一，直接用上述证明也会出现层数损失。譬如法向厚度与 $R$ 同阶时，把每个标签当作 $w=1$ 的单面标签会有 $R$ 层，且 $\sum_{\ell} t_\ell |d_{\ell x}|$ 在整个厚盒中都是 $R^{-e/2}$，由整盒行和只能付 $O(R^{(3-e)/2})$。因此尚不能从 (1) 去掉粗格限制。把以往报告仅保留分层投影的做法也会改变真实观察滤过，不能用它代替在全体真实过去上计算的后验。
