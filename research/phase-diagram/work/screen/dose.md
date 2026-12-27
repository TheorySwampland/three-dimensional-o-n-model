# 只在精度为对数除以环厚的报告上看一枚桥

研究推导，待复核。沿用[两枚外腿](pair.md)、[局部差分任意矩](filter.md)，取其中一阶绝对预测版本及 $4d$ 的普通行和门槛。直接使用[实场协方差](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)及[逐路平均](../../../ising-to-o-n/work/continuity/noisy-path.md#一条带削弱参数的路)。与[冻结符号](spread.md)分开使用。本页仍是余图检验，不预设实际模型已经满足检验。

## 一次很弱的报告

固定胞 $D$ 及一份旧历史。$I=o+(Q_{4r}\setminus Q_{3r})$，$w=y$ 或 $\Sigma_D$。取确定的 $L_0$ 充分大，令
$$
                     \tau=L_0\log(2r)/r.
$$
只在 $I$ 读完整自旋 $dY_j(t)=S_j\,dt+dB_j(t)$，$B$ 为独立标准布朗运动，$0\le t\le\tau$。记 $\mathcal Y_t$ 为报告，$M_w(t)=E'[X_w\mid\mathcal Y_t]$，以下报告也在 $E'$ 内平均。对任一预定 $H$，选 $L_0=L_0(H)$，有
$$
         P_D^{(1)}(w)\le E'|M_w(\tau)|
              +C_H r^{-H}\sum_{i\in o+Q_{4r}} K'_{iw}.             \tag{1}
$$
控制的是外磁腿向内壁的绝对预测。$w$ 不要求在有限范围内有归一化的体积或二阶矩。

先在原余图以 $a_i=K'_{iw}/2$ 记一个活动实色的普通桥总质量，$K'$ 是实际复腿单位。加入报告后把 $S_i,S_j$ 间的条件协方差算子用标记路上盖，普通边只保留最强系数 $\gamma$，各处实际长度在边、场和端点均保留。未报告前这一路正是活动实色的普通桥，因该色不能接到原被动实场，见[真实标记路 (1)](noise.md#固定一批活动投影)的空 $D$ 情形。报告区原自旋均为单位长度，二次常数可提到配分外。平均后若还额外给定某些完整真自旋，路须避开它们，且每条路获得折扣
$$
           \exp\left[-\frac t2 A(\ell)\right],
          \qquad A(\ell)=\sum_{j\in I}(1-p_j^2).
$$
$p_j$ 为路上全部削弱以后的相对长度。沿路每个不同访问点的最后一次削弱都有固定正概率令 $p_j\le1/2$，条件于其余参数依然成立，因为单点作用有界。故越过 $I$ 的路在 $t=\tau$ 时平均折扣至多 $C_H r^{-H}$，按[每个走过的点](../../../ising-to-o-n/work/continuity/noisy-path.md#每个走过的点)计算，阶数可加大。

按任意次序在已有 $\mathcal Y_\tau$ 后再逐点给出 $o+\partial Q_{3r}$，一个新壁点 $j$ 对 $M_w$ 的鞅增量一阶代价至多
$$
          C E'\sum_{v\sim j} K^\circ_{vw}(\mathcal Y_\tau,S_J)
$$
其中 $J$ 含当前点和此前各点，右侧的核取删去 $J$ 后的实际标记路上盖，已知邻点的项可舍。确实在两个可能的 $S_j$ 值间沿弦插值，导数只涉及邻点与 $X_w$ 的条件协方差。改成第三个真实点值时，各未削弱配分及路后配分的比都在共同常数内，因只改变少数有界入射作用。可用[两点条件密度](../../../ising-to-o-n/work/continuity/noisy-path.md#两个点的条件密度)的同一比较。每条右侧路都需越过除至多两层以外的整个 $I$，故逐路平均后求和给 (1) 的余项。最后用条件 Jensen 去掉在内壁以外附加的报告。

## 只计超出路径时间的漂移

对 $i\in I$，$L_i(t)$ 为给定 $\mathcal Y_t$ 后从 $w$ 至 $i$ 的标记路上盖，$L_i(0)=a_i$。若 $a_i=0$，相应各项均读零。给定一条原桥 $\ell$，在削弱余图上将 **$p_j S_j$** 送入同一报告，所生似然以 $f_{\ell,t}$ 记，未削弱报告以 $f_t$ 记，都相对标准布朗参考。以 $\Pi_i$ 记原桥权，质量 $a_i$。则
$$
          L_i(t)=\int e^{-t A(\ell)/2}
                         \frac{f_{\ell,t}}{f_t}\,d\Pi_i(\ell).
                                                                    \tag{2}
$$
这由保留原来的二次常数再逐路消去报告得到，不要求报告给定时还有空轴。

把 (2) 内的权按 $L_i(t)$ 归一，记作 $\widehat E_{i,t}$。记
$$
  \begin{split}
       A_i(t)&=\widehat E_{i,t} A(\ell),\\
       b_{i,j}(t)&=\widehat E_{i,t}
                    E'_\ell[p_j S_j\mid\mathcal Y_t]
                                      -E'[S_j\mid\mathcal Y_t],
                                     \qquad j\in I .
  \end{split}
$$
内层 $E'_\ell$ 用路后余图及其自身的报告条件核，输入同一批实际报告值。$b_i$ 为全部这些向量的拼接。在真报告的创新布朗运动 $W$ 上有
$$
        dL_i=L_i b_i\cdot dW-\tfrac12 L_i A_i\,dt .                 \tag{3}
$$
确实 $dW_j=dY_j-E'[S_j\mid\mathcal Y_t]dt$，给定信号下的布朗似然求导后对信号平均，对 $f_{\ell,t}/f_t$ 用商法则即是上述漂移差乘该似然比的随机积分。固定有限图及有限 $\tau$，信号有界，故各阶积分可先停再取极限。

给 $1<p<2$，定义
$$
    D_{w,p}=\frac p2\int_0^\tau
       \sum_{i\in I}E'\left[
         L_i(t)^p\big((p-1)|b_i(t)|^2-A_i(t)\big)_+\right]dt .
$$
于是有**无条件上盖**
$$
        \boxed{\quad E'|M_w(\tau)|
               \le C_p\sqrt\tau\,
                       \left(\sum_{i\in I}a_i^p+D_{w,p}\right)^{1/p}.
             \quad}                                                 \tag{4}
$$
由 (3) 对 $L_i^p$ 作 Itô 微分，正漂移的积分正是上式 $D_{w,p}$ 中第 $i$ 项。故任一不超过 $\tau$ 的停时后，$E'L_i^p$ 仍不超过 $c_i=$ 初值 $a_i^p$ 加该项。对 $U_i=\sup_{t\le\tau}L_i(t)$，在首达 $x>0$ 处停，得 $\Pr(U_i\ge x)\le c_i/x^p$。在 $v=(\sum_i c_i)^{1/p}$ 截平，各小项用二范数，大项用一次和，
$$
 E'\left(\sum_i U_i^2\right)^{1/2}
   \le \left(\sum_i E'\min(U_i,v)^2\right)^{1/2}
                       +\sum_i E'[U_i\mathbf1_{\{U_i>v\}}]\le C_p v .
$$
$v=0$ 平凡。真预测鞅 $M_w$ 初值零，其积分系数为 $\operatorname{Cov}(X_w,S_i\mid\mathcal Y_t)$，逐点模至多 $L_i(t)$。按 Burkholder–Davis–Gundy 的一阶上盖，得到 (4)。这里只用了首达时刻的矩，不要求上确界自身有 $p$ 阶界。

## 指数的余量

令 $p_y,p_s\in(1,2)$，$s$ 对应 $\Sigma_D$，在上述每只胞上取以下检验，
$$
 \begin{split}
       D_{y,p_y}&\lesssim r^{\eta_y p_y}
                          r^{-2(p_y-1)}\mathcal H_D^{p_y},\\
       D_{\Sigma_D,p_s}&\lesssim r^{\eta_s p_s}
                                  r^3(C_* S)^{p_s},\\
         2/p_y+3/p_s+\eta_y+\eta_s &< 3,\qquad \eta_y,\eta_s\ge0 .
 \end{split}                                                         \tag{5}
$$
则[一访项](../approach/predict.md#只有普通行和的条件)可去掉。确实第一种原始 $\sum a_i^{p_y}$ 由[真实未冻切口 (7)](pair.md#一个容许幂损失的检验)和一次和给出，第二种由行和门槛。故 (1)、(4) 的乘积至多
$$
       C\log(2r)\,r^{-3+2/p_y+3/p_s+\eta_y+\eta_s}\,
                                        C_* S\mathcal H_D
$$
及任意幂余项。按[一阶差分检验 (3)](filter.md#降到一阶)取 $\epsilon$ 小、$r$ 的幂大即可。尤其两种端同取 $p>5/3$ 时尚有严格余量。

若 $(p-1)|b_i|^2\le A_i$ 在两组均成立即可令 $\eta=0$，此形式比 (5) 更强。这里未证这种点态比较或 (5)。该条件涉及一次原桥削弱后真实报告的漂移，指数折扣及停止积分均在 $O(\log r/r)$ 的格点精度以内。
