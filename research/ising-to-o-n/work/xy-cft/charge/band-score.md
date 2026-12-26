# 低能向量的真角得分与旋转的乘法表示

**条件推导，待复核。** 取[整个低能带的角荷](scalar.md)中的三维临界自由 XY、标准柱曲率界与密度一尺度。第零层律为 $\pi$，$P$ 为真实转移。对非零实光滑紧支 $f$，记
$$
    U_s v=L_s(v\circ\tau_s)=e^{\mathrm i sQ}v,\qquad
    Z=(\log L_s)'_{s=0},\qquad V=\int|\nabla f|^2.
$$
这里 $L_s$ 始终取**真空整层**的[平方根似然](likelihood.md)，不会随低能向量而改写。$M_g$ 表乘法算子，$[z]_K=\max(-K,\min(z,K))$。

## 结果

固定 $B<\infty$，允许整层上任意复值单位向量 $v=v_R$ 满足
$$
                R\langle v,(1-P)v\rangle\le B .
$$
在概率 $d\nu_v=|v|^2d\pi$ 下有
$$
  \boxed{\begin{aligned}
      &(v\circ\tau_s)/v\ \longrightarrow 1\quad\text{依概率},\\
      &Z\ \Longrightarrow N(0,V),\\
      &\log L_s=sZ-s^2V+o_{\Pr}(1).
  \end{aligned}}                                                    \tag{1}
$$
第一行适用每个固定实 $s$，第三行余项连同一阶导数在紧区间上一致。有限组测试的得分联合高斯收敛，协方差为梯度内积。并未要求 $\nu_v$ 相对 $\pi$ 有一致大于一阶的密度矩，允许它集中在真空下很稀有的事件上。

记 $\Pi=\mathbf1_{[0,B/R]}(-\log P)$，对任意有界连续 $g$ 有
$$
  \boxed{\begin{aligned}
    \|\Pi M_{g(Z)}\Pi-\mathbb E_{N(0,V)}g\,\Pi\|&=o(1),\\
    \lim_{K\to\infty}\limsup_R
       \|(U_s-M_{\min(K,\exp(sZ-s^2V))})\Pi\|&=0,\\
    \lim_{K\to\infty}\limsup_R
       \|(\mathrm iQ-M_{[Z]_K})\Pi\|&=0 .
  \end{aligned}}                                                    \tag{2}
$$
后两行只限制输入能带，对输出没有限制。这里用截断，尚未断言 $Z^2$ 在全部 $\nu_v$ 下一致可积。

## 对数模的相位检验

记 $b(s)=e^{-s^2 V/2}$。由[转角压缩 (1)](scalar.md#结论)对每个固定 $D$ 截到能量 $D/R$，高能尾的范数平方至多 $B/[R(1-e^{-D/R})]$。先取尺度极限再令 $D\to\infty$，得
$$
             \langle v,U_s v\rangle=b(s)+o(1).
$$
置 $u=|v|$。因 $P$ 为可逆 Markov 核，此式也适用于 $u$ 及
$$
         u_t=u e^{\mathrm i t\log u},\qquad t\in\mathbb R
$$
在零处延拓为零。确实 $x\mapsto x e^{\mathrm i t\log x}$ 在非负半轴上的 Lipschitz 常数至多 $\sqrt{1+t^2}$，一步平方差足以控制相应能量。

对固定 $s$ 取质量元 $d\lambda_s=u L_s(u\circ\tau_s)d\pi$，两处模为零的位置没有质量。由
$$
 \int e^{\mathrm i t\log((u\circ\tau_s)/u)}d\lambda_s
                =\langle u_t,U_s u_t\rangle\longrightarrow b(s),
$$
在 $\lambda_s$ 下对数比依测度趋零。再比较 $v,u$ 两份压缩的实部，得两处复相位之差的弦长也趋零。因此 $(v\circ\tau_s)/v\to1$ 于 $\lambda_s$。

写 $J_s=L_s(u\circ\tau_s)/u$ 于 $u>0$，此时 $d\lambda_s=J_s d\nu_v$。由换元 $\mathbb E_{\nu_v}J_s^2\le1$，故
$$
       \limsup_R\mathbb E_{\nu_v}(1-J_s)^2
                            \le 2(1-b(s))\le V s^2 .
$$
在 $J_s>1/2$ 处可用 $\lambda_s$ 控制。于是对每个 $\epsilon>0$，
$$
       \limsup_R\nu_v\{|(v\circ\tau_s)/v-1|>\epsilon\}
                                  \le4V s^2 .                       \tag{3}
$$

## 从二次误差到无误差

由[真空对数半凸性](likelihood.md#凸性和换元)，存在固定常数 $C$ 使
$$
             \ell_R(s)=\log L_s,\qquad
              \ell_R(s)+Cs^2\text{ 凸},\qquad
               L_s\ge e^{sZ-Cs^2}.
$$
先断言 $Z$ 在 $\nu_v$ 下紧。事实上取 $s>0$，在模比至少 $1/2$ 且 $Z\ge K$ 的事件上，$J_s\ge e^{sK-Cs^2}/2$。故该尾的上极限至多 $4V s^2+4e^{-2sK+2Cs^2}$。依次送 $K\to\infty$、$s\downarrow0$，负尾换 $-s$ 即可。

固定 $s$，限制到 $|Z|\le K$，故从零到 $s$ 的所有 $L_t$ 均至少为 $c_{s,K}>0$。将位移分成 $m$ 次，每次 $h=s/m$。每步要求相对复误差不超过 $\delta/m$，其中 $0<\delta<1/4$。若前 $j$ 步都满足，则 $|v\circ\tau_{jh}|\ge u/2$。因此从初始 $\nu_v$ 看，首次坏步发生在第 $j+1$ 步的概率至多是
$$
         4 c_{s,K}^{-2}\,
                 \nu_v\{|(v\circ\tau_h)/v-1|>\delta/m\}.
$$
这是把初始权放大到 $4 c_{s,K}^{-2} L_{jh}^2 |v\circ\tau_{jh}|^2$ 再换元。固定 $m$ 用 (3)，全部坏步的概率上极限至多 $16 c_{s,K}^{-2} V s^2/m$。没有坏步时总相对误差至多 $e^\delta-1$。依次送 $m\to\infty$、$K\to\infty$、$\delta\downarrow0$，即得 (1) 第一行。

## 改权后的真空似然

每个 $\ell_R(s)$ 在 $\nu_v$ 下紧，下方用切线，上方用 $J_s$ 的二阶矩与模比收敛。凸性使 $\ell_R$ 在局部一致拓扑紧，稍大区间的端点与原点切线足以给割线界。取任意轨道极限 $\ell$，记 $L=e^\ell$。每个固定 $s$ 有 $J_s-L_s\to0$ 依概率，因而 $\mathbb E L(s)=b(s)$。还可传递二阶换元。确实
$$
  \mathbb E_{\nu_v}[J_s^2\mathbf1_{\{J_s>K\}}]
                    \le \nu_v\{J_{-s}<1/K\},
$$
由两次相反位移的比值互为倒数。右侧尾可忽略，因 $J_{-s}$ 的极限严格正。对任意有界连续轨道检验 $F$，换元得
$$
  \mathbb E_{\nu_v}\!\left[J_s^2
          F\big(\ell_R(s+\cdot)-\ell_R(s)\big)\right]
      =\mathbb E_{\nu_v}\!\left[
               \mathbf1_{\{u\circ\tau_{-s}>0\}}F(\ell_R)\right].
$$
缺失事件由 (1) 首行趋零。于是 $L$ 满足[正似然刚性](rigidity.md)的换元及半凸性，必有 $\ell(s)=sZ_\infty-s^2V$，$Z_\infty\sim N(0,V)$。凸性在可微极限处将导数一起传到局部一致收敛，证明 (1)。对有限多个测试取线性组合即可。

## 算子结论

(1) 对每一条许可向量序列成立，所以有界实 $g$ 的第一行由自伴二次型给出，复值取实虚部。这里 $g$ 如题设为连续函数。再在 $\nu_v$ 下看 $(U_s v)/v$，它依概率与 $L_s$ 相差趋零，模平方为 $J_s^2$ 一致可积。$u=0$ 处的 $U_s v$ 二阶质量由换元为 $\nu_v\{u\circ\tau_{-s}=0\}\to0$。故与截断乘子的差平方范数趋向相应高斯轨道的截断误差，得到第二行。

在严格能带上，[角荷二阶矩](scalar.md#结论)还使
$$
   \left\|\left(\frac{U_s-1}{s}-\mathrm i Q\right)v\right\|^2
     \ \longrightarrow\
      \int\left|\frac{e^{\mathrm i s x}-1}{s}-\mathrm i x\right|^2
                                                     dN(0,V)(x)
$$
一致于带内单位向量。右侧在 $s\to0$ 时趋零。用第二行将差商换成截断的真角乘子，再用第一行比较这个乘子与 $[Z]_K$。高斯下 $(e^{sZ-s^2V}-1)/s\to Z$ 于二阶均值。先取小而固定的 $s$，再让指数截断及 $K$ 充分大，最后送 $s\to0$，得 (2) 末行。
