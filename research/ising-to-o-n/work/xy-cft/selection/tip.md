# 每一段压强费用下的零角、短臂和作功

**更新。** 下文的角矩上盖改由[阶梯转矩 (4)](torque.md#用一条固定阶梯同时控制所有小角)给出，不依赖异侧薄带。下文应先读几何比较，再套用该处的上盖。

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，使用[共同方向和平移平均](../modular/mean.md)及其 $P_k,\sigma$。令 $\ell=\log2$，$q=(1-\sigma)^3/64$，$\omega(b)=(1+|\log b|)^{-q}$。对每个 $k\ge1$、$0<b,v\le1/16$，有
$$
 \boxed{\begin{aligned}
   \int_0^{k\ell}\!\!\int_0^b J_\infty(e^t,\theta)\,d\theta\,dt
        &\lesssim \omega(b)P_k,\\
   0\le\int_0^{k\ell}(Y-F_v)(t)\,dt
        &\lesssim\omega(v)P_k .
 \end{aligned}}                                                     \tag{1}
$$
$Y$ 是[直臂总量](../modular/sweep.md#直臂)，$F_v$ 是相对延伸 $v$ 的有限割线。采用[双肩的力和作功](../modular/fillet.md#公式)，令 $0<R,r\le2^k$，$1/\Lambda\le R/r\le\Lambda$。还有
$$
 \boxed{\begin{aligned}
     (R+r) I_b(R,r)
     +\int_{-\infty}^0[W_b(Re^s,re^s)+W_b(re^s,Re^s)]\,ds
               \lesssim_\Lambda \omega(b)P_k .
 \end{aligned}}                                                     \tag{2}
$$
没有设压强均值上界，也没有预设 $x=y$。除数是整个前缀的实际压强费用。时间积分的结论不保证在任意指定平移根上有不带该费用的同一估计。[逐档求和](torque.md#直臂力和有限割线)给出更强的可和性。

## 圆角的单侧上界

置 $g=Y-X$，采用[孤立圆角](../secant/cap.md#孤立的圆角)的扣周长熵差 $E_b(t)$ 及 $\Delta_b$。令 $0<R\le2^k$，$T=\log R$。则有
$$
    -C b^3 P_k\le E_b(T)\le
                   A_b(\log(2R))+C b^2 P_k
                \lesssim b\,\omega(b) P_k .                        \tag{3}
$$
下界直接用
$$
         2E_b(T)=\int_{-\infty}^T
             [\Delta_b(e^t)-(2\tan(b/2)-b)g(t)]\,dt,
$$
$\Delta_b\ge0$，以及[圆盘和条带](../modular/sweep.md)的 $\int_{-\infty}^{k\ell}|g|\lesssim P_k$。

上界在[直线端的有限框角导数](../secant/line.md#绕切点转动外支线)中保留符号。具体地，在大方框 $Q=(-H,H)\times(-3H,3H)$ 内将支撑角 $W$ 换成半径 $R$ 的圆角 $A\subset W$，开角从零积至 $b$。固定当前角 $c$，记切点至尖顶的距离为 $D_c=R\tan(c/2)$，从切点沿活动射线向外量弧长 $l$，到框端为 $l_*$。尖角一直读到 $l=-D_c$。扣周长熵差的变化率为
$$
  \int_{-D_c}^{0} l h_{Q,W}\,dl+
       \int_0^{l_*} l(h_{Q,W}-h_{Q,A})\,dl
                      +\tfrac12 s_* R\tan^2(c/2).
$$
第二项的被积函数非正，故对 $H$ 足够大可把上端改成 $R$ 得上界。此后在有界段内由单点界和穷竭送 $H\to\infty$，并用凸图形的单侧增量非负去掉 $-l h_A$。由[无限角总积分](../secant/corner.md#局部式)，上界成为
$$
 \begin{aligned}
    &\int_{-D_c}^R l K_c(l+D_c)\,dl+D_c\int_0^\infty K_c(l)\,dl\\
    &\hspace{16mm}
       =m_c(\log(R+D_c))+D_c\int_{R+D_c}^\infty K_c(l)\,dl .
 \end{aligned}
$$
这里 $K_c(l)=K(\pi-c,l)$，$m_c$ 如[阶梯转矩 (4)](torque.md#用一条固定阶梯同时控制所有小角)。尾项至多为 $C c P_k$，因为 $K_c\le B_0$，按 $[2^{j}R,2^{j+1}R]$ 切段，使用[半圆盘积分](polygon.md#端点的局部误差)及 $P_{k+j}\lesssim 2^{\sigma j}P_k$ 即可。$R<1$ 也可直接用无穷角总积分。从零积到 $b$，再用阶梯转矩的上界及 $P_{k+1}\lesssim P_k$ 得 (3)。

另一方面，将[单肩缺额](../modular/angle.md#半径方向)对折，在 $0<\theta<b/4$ 有
$$
    \tan(b/2)-\tan(\theta/2)\ge c b,\qquad
    W^{\rm solo}_b(t,\theta)\ge J_\infty(e^t,\theta)/2
$$
其中 $W^{\rm solo}$ 表示[单肩读数](../modular/solo.md#误差)，与双肩作功区分。由 $\Delta_b$ 的定义，$\Delta_b(e^t)\ge c b\int_0^{b/4} J_\infty(e^t,\theta)\,d\theta$。与 (3) 合并，令 $R=2^k$ 即得 (1) 第一行。这里及下文只须先处理充分小的开角，固定正下界以上用原有总量上界即可。

## 有限割线

把[圆角割线 (4)、(5)](../secant/round.md#固定边数的圆角)用于整个前缀。具体地取非负光滑函数 $\psi$，在 $[0,k\ell]$ 上为一，支在 $[-1,k\ell+1]$ 内，$\|\psi\|_{C^1}\le C$。令 $\eta=v^{1/8}$，取二进 $n$ 满足 $v^{-1/16}\le n\le v^{-1/8}$，$\phi=\pi/(2n)$。有
$$
      \int\psi(Y-F_v)
        \le \int\psi(t)
           \left[\int_0^\phi J_\infty(e^t,\theta)\,d\theta
                         +2U_{4\phi}(t)\right]dt
             +C[\eta+v n^3\eta^{-2}]P_k .                           \tag{4}
$$
说明这个版本的费用。由[同高外包 (3)](../secant/extension.md#从直臂到正多边形)舍去非负条件差，直边项 $\mathcal B$ 只向过去平移，在负半轴也可积，故付 $C v n^3\eta^{-2}P_k$。将该处 $\partial_1\mathcal P_n$ 按圆角割线 (4) 展开，两份 $g$ 和 $L_n$ 的自变量位移都是 $O(\eta)$，平移 $\psi$ 只付 $C\eta P_k$，前面的 $\lambda^{-1}$ 也只差 $O(\eta)$。余下的全导数用分部积分，按该页 (3) 上盖为 $C\int|\psi'(t)|\int_{t-C\eta}^{t+C\eta}Z(s)\,ds\,dt\lesssim\eta P_k$。这里 $Z$ 只读前缀及两端的固定延伸。于是得 (4)，没有要求端点离 $0,k\ell$ 远于 $|\log v|$。

对允许的 $n$ 作等权平均。第一项由 (1) 第一行控制，负时间一段按 $J_\infty(e^t,\theta)\lesssim e^{2t}\theta$。第二项对这些 $n$ 的和在 $\psi$ 下至多为 $C P_k$，由[各角带的和](../modular/solo.md#误差)及负时间单点界。因可选边数至少有 $c|\log v|$ 个，平均后付 $C P_k/|\log v|$。误差中的 $\eta+v n^3\eta^{-2}\lesssim v^{1/8}$。再用 $Y\ge F_v$，得到 (1) 第二行。

## 力和作功

先取 $r=R$。若 $R\le b^{-3/2}$，将双肩锐化为相同斜率的两条射线，由[力单调](../secant/join.md#两种力)及[共线起步](straight.md#共线起步)，
$$
           R I_b(R,R)\le R F_b(0)\le C R b^2\le C\sqrt b .
$$
这里 $F_b(0)$ 是该处两条共线射线的水平力，与割线记号无关。若 $R>b^{-3/2}$，令 $b'$ 在 $[2b,\sqrt b]$ 内变化，$z'=\log(R\tan(b'/2))$。区间内 $0<z'\le k\ell$，其长度至少为 $c|\log b|$。对[作功的一致公式 (4)](../secant/work.md#再换回两弧)中与角度无关的可用费用 $L$，可取一个 $b'$ 使 $L(z')\lesssim P_k/|\log b|$。代入该式及 (3)，得到
$$
 \begin{aligned}
    \pi R I_b(R,R)
       &\le M_{b'}(R,R)-D_*(R)\\
       &=\frac{2\pi}{b'}[A_{b'}(z')-E_{b'}(T)]+O(L(z'))
                        \lesssim \omega(b) P_k .
 \end{aligned}
$$
第一行只用 $I$ 随角度不减和 $b'\ge2b$。对于不同半径，按半径单调性把两个都改成较小者，得到 (2) 中力的上界。对不够小的 $b$ 也可直接用[力上界](../modular/pivot.md#固定第二端点的转动与水平力上界)。

最后由[双半径变分](../modular/fillet.md#公式)和[孤立角原始函数](../secant/cap.md#孤立的圆角)，
$$
 \begin{aligned}
  &\int_{-\infty}^0[W_b(Re^s,re^s)+W_b(re^s,Re^s)]\,ds\\
  &\hspace{12mm}
     =\frac{R+r}b\int_0^b I_c(R,r)\,dc
                         +\frac{E_b(\log R)+E_b(\log r)}b .
 \end{aligned}
$$
负无穷的端项由小半径的单点界和锐化力上界消去。用刚得到的力上界及 (3) 即得 (2)。特别地，这个估计同时允许固定标签、取标签概率平均和在 $[0,b]$ 作开角平均。
