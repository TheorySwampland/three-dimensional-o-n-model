# 用两枚远端拼接内窗，恢复两条接入桥后的磁场

**研究推导，待复核。** 取[两远端质量](square.md)的假设和结论，特别是两枚远端互离或取两份外环带光滑非负窗，固定有限 $N\ge3$。沿用该页实腿的 $\sqrt2$ 和内窗磁尺度。$\Pi_P$ 是指定桥表，按[真实时间公式](../traceaxis/active.md#普通链的绝对时间)只除一次真空配分。$P$ 由 $(w,l),(w',l')$ 及任意固定条内窗桥组成，所有内窗均为非负光滑紧支。读完表后剩余平方半径 $q$，$\mathbf Y$ 是在 $q$ 上抽取的真实磁场，格点实色含剩余半径。

## 结论

令 $d\pi_P=d\Pi_P/(W_w W_{w'})$。对内尺度的任何固定磁窗多项式 $M$，有
$$
   \boxed{\quad
       \int\left|\langle M(\mathbf Y)\rangle_q-
                                 \mathbb E_{\rm G}M(\mathbf X)\right|^p
                                     d\pi_P\longrightarrow0 ,
                               \qquad 1\le p<\infty .
          \quad}                                                    \tag{1}
$$
$\mathbf X$ 的每轴协方差为 $G$。固定的 $P$ 总质量一致有界。两枚内窗端点相同取 $l=l'=f$ 时两条接入桥的总质量已由[双弱二阶](square.md#结论)给出。不同端点时 (1) 本身不区分两种接法的质量。

以下对[单弱腿拼接](../unmarked/extra/weak.md)作两处改动。两头的微分都用远腿，将可走任意拼接边的剩余路放在两条接入路之间。不能把不使用拼接边的整条 $w\to w'$ 路质量按 $W_wW_{w'}$ 一致上控。

## 同窗及协方差差额

取非负光滑内窗 $f$，格点规范至 $V(f,f)=1$。令 $W=V(w,f)$，$W'=V(w',f)$，所以 $W/W_w,W'/W_{w'}\to\int f>0$，右边 $f$ 取连续极限。对 $k\ge2$，置
$$
  P_k=((w,f),(f,f)^{k-2},(f,w')),\qquad
    d\pi_k=d\Pi_{P_k}/(W W'),\quad \rho_k=\|\pi_k\| .
$$
由[双弱磁源次数 (5)](square.md#两枚同号腿的磁源次数)，
$$
 \begin{gathered}
            0\le\rho_k\le1,\qquad \rho_k\to1,\qquad
       \int\langle Y_1(f)^{2j}\rangle_q\,d\pi_k
                       =(2j-1)!!\,\rho_{k+j}.
                                                                    \tag{2}
 \end{gathered}
$$
具体地，在原图以 $\Sigma_f=(X_w^1 X_{w'}^1-X_w^2 X_{w'}^2)/(WW')$ 取 $e^{t X^1_f}$，其极限为 $t^2 e^{t^2/2}$。格点 $t^{2k-2}$ 系数为 $\rho_k/[2^{k-2}(k-2)!]$，因为外腿直连的两项恰相消，剩下两根外腿各去一根内腿，每个固定配对权都相同。上界同该页，最后一个等式只加 $2j$ 根同轴新腿，在末图上作实配对即可。

取 $0<t\le1$，$0<\delta\le1/4$。记
$$
 \begin{aligned}
   M_q&=\langle e^{tY_1(f)+\delta Y_1(f)^2/2}\rangle_q,\qquad
   J_k=\int M_q\,d\pi_k,\qquad J_0=M_{\mathbf1},\\
   Z&=(1-\delta)^{-1/2}\exp\{t^2/(2(1-\delta))\}.
 \end{aligned}
$$
由 (2) 及 W，$J_0,J_k$ 连同任意固定阶 $t$ 导数都趋于 $Z$ 的相应量，且按 $k$ 有独立的上界。以下带 $t,\delta$ 的期望均按 $J_0$ 归一。在[单色长边图](../unmarked/extra/join.md#半径正则化和一根单色长边)中，令 $A(w,w')$ 为第一色两外腿直接相连、可走新长边的权。则
$$
   \boxed{\quad
      0\le\frac{A(w,w')-\operatorname{Cov}_{t,\delta}
                          (X_w^1,X_{w'}^1)}{W W'}\longrightarrow0 .
       \quad}                                                       \tag{3}
$$
确实不用新边的直接路恰是 $\langle X_w^2 X_{w'}^2\rangle_{t,\delta}$，上标二表示第二色。用 $j\ge1$ 枚新边时，按真实格步将它们切开，依次留下 $P_{j+1}$，每枚新边付 $\delta$。所以 (3) 中间量等于
$$
   \frac{\sum_{j\ge1}\delta^j J_{j+1}}{J_0}
         -\langle\Sigma_f\rangle_{t,\delta}
         +\frac{\langle X_w^1\rangle_{t,\delta}}{W}
                     \frac{\langle X_{w'}^1\rangle_{t,\delta}}{W'} .
$$
第一项趋于 $\delta/(1-\delta)$。第二项不带负号的极限为
$t^2/(1-\delta)^2+\delta/(1-\delta)$，由上面 $t^2 e^{t^2/2}$ 的公式再在 $t$ 加一个方差 $\delta$ 的独立中心正态数后平均，按 (2) 支配。最后两份单弱磁化除以各自响应都趋于 $t/(1-\delta)$，见[相对单腿 (6)](../unmarked/extra/weak.md#带相对误差的槽路拼接)。三项相消，证毕。

## 把剩余路放在两头之间

采用[槽路公式 (3)–(11)](../unmarked/extra/join.md#槽路的物理读法)，固定有限图后先送槽数 $m\to\infty$。在全槽作 $w,w'$ 的两个方向微分，取 $w$ 为自适应方向，另一根为混合导数。该文 (8) 的总差在 $m\to\infty$ 后恰为 (3) 的分子。$C,V,d,\eta$ 在本段代表所引页的标量矩阵和常数，$d=1-\delta f^\top C f$，$\eta=\delta/d$。在各逐路非负差中，起端 $Vw$、末端 $Vw'$ 各截到 $Cw,Cw'$。

给定按 $P_k$ 排列、都只用基础边的槽路表 $\Gamma$，保留同一双线性收缩 $B_\Gamma$。按下面两种方式从全路的差中取出子和。

* 把这 $k$ 段沿顺序用 $k-1$ 枚拼接边接起来。相对于全基础槽路权 $W_{P_k}(\Gamma)$ 多一份 $\eta^{k-1}$。切开全部拼接边唯一恢复。
* 在首段和第二段之间另加一条余槽路 $\sigma$，该路允许内部用任意拼接边，两个端因子取 $Vf=Cf/d$。于是相对于 $W_{P_k}(\Gamma)w(\sigma)$ 的公共因子为 $d^2\eta^k$。具体地，首段与 $\sigma$ 之间及 $\sigma$ 与第二段之间各接一枚，随后再有 $k-2$ 枚。只切**第一枚和最后 $k-1$ 枚**拼接边，唯一恢复 $\Gamma,\sigma$。各段至少一个槽，包括 $k=2$。余路和 $\Gamma$ 的张量可按逐槽交换重新放到两侧，$B_\Gamma$ 及匹配展开没有次序变化。

两次公共因子在固定 $\delta>0$ 时都有正极限。若拼接用到 $z^j$，用[相位的非负差](../unmarked/extra/weak.md#带相对误差的槽路拼接)以 $2^j$ 代价去掉这 $j$ 枚相位。第二次不撤 $\sigma$ 内部的相位。因此[拼接式 (9)–(10)](../unmarked/extra/join.md#两次拼接)两处求和的误差均为 $o(W W')$。剩余槽的两次导数仍全是 $f$。在[反向配方](../unmarked/extra/join.md#在剩余槽上反向估计)令 $b(q)=M'_q/M_q$，撇号指 $t$ 导数。对 $W_{P_k}$ 加权的配方误差用 Cauchy，一项为上述 $o(WW')$，另一项由 $C WW' J_k^{(4)}/J_0$ 控制，和[单弱端的末图定心](../unmarked/extra/weak.md#定心在各份末图的实际均值)相同。这里先在每张固定图上用剩余槽数 $n_i/m$ 逼近 $q_i$，只需 $b$ 在这张图上有界连续，对远端响应无统一性要求。

于是保留 $\sigma$ 内全部长边，在 $m\to\infty$ 后读成
$$
          \sum_{j\ge1}\delta^{j-1}J_{k+j}
               \le\int\left(M''_q-\frac{(M'_q)^2}{M_q}\right)d\pi_k
                                      +o(1).
$$
左边趋于 $Z/(1-\delta)$。把右边配到常数 $t/(1-\delta)$ 的二阶矩，后一项的极限也为 $Z/(1-\delta)$。所以
$$
            \int\frac{|(1-\delta)M'_q-t M_q|^2}{M_q}\,d\pi_k\to0 .
$$

## 取回所有磁矩

取 $t=\delta$ 先固定后趋零。[回到无场](../unmarked/extra/weak.md#回到零场并读出任意指定配对)的同一展开给
$$
                 \int(V_q(f,f)-1)^2\,d\pi_k\longrightarrow0 .
$$
这里无需速度。具体地，分子的括号除以 $t$ 后与 $V_q(f,f)-1$ 的一次范数之差至多 $C t$，由 (2) 对一小段正平方指数的一致上界。固定 $t$ 时方程和 Cauchy 给一次范数趋零，再由四阶矩插值即可。

任意固定两接入桥和其余受控桥的 $\pi_P$ 由同窗表支配，因可以用同一内窗罩住所有非负内端。再对更大的固定窗作上述定标与极化，给 $\pi_P$ 下所有固定窗的 $V_q$ 二阶逼近。要读额外内窗桥的指定配对质量，从最后一条向前逐次把 $V_q$ 换成 $G$，每一步的绝对误差都在此前的桥表上积分，只需上述结论用于加若干普通桥的 $P$。最后把各色磁矩按相容的指定配对求和即得 (1) 的一次范数，任意高矩由 (2) 与同窗支配、条件 Jensen 得到。这个结论不读取两个远端直接相连的路径。
