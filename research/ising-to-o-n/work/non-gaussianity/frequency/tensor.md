# 二荷的额外二点必另付角流谱

**研究推导，待复核。** 三维临界球面模型，固定 $N\ge3$。假设 W，沿[磁链](../tensor/apply.md#结论)的共同子列工作。要求
$$
       G(x)=1/|x|,\qquad
       b_l/b_R\le C_0(R/l)^\sigma\quad(1\le l\le R),\qquad
                          1<\sigma<3/2 ,
$$
其中 $g_R=E[z_0\bar z_{R e_1}],\ b_R^2=E[z_0^2\bar z_{R e_1}^2]$，$e_1$ 为切向轴。记 $K(x)$ 为后者按 $b_R^2$ 定标的分离核，$\alpha$ 为磁链系数。以下写
$$
     e(a)=a^2 K(ae_1)-2\alpha^2,\qquad a>0 .
$$
由[磁链二点夹逼 (3)](../tensor/apply.md#结论)知 $0\le e(a)\le 2\alpha^2$，$e(1)=1-2\alpha^2$。这里不用全阶纯张量极限的具体公式。

## 结论

若[法向短距量 (1)](bound.md#可容许的历史增长)对某个 $0<\delta<2$ 有界，取任一[正时间质量](mass.md) $\rho$，记
$$
        d\rho_{\rm ex}(M)=d\rho(M)-dM/(8\pi)\ge0.
$$
则每个固定 $p>0$ 均有
$$
   \boxed{\qquad
       e(a)^2\le C_{N,p}\ a
            \int_{[0,\infty)}(1+aM)^{-p}\,d\rho_{\rm ex}(M)
                    \qquad(a>0).
        \qquad}                                                     \tag{1}
$$
常数不依赖 $a$。这个比较将二荷在距离 $a$ 的偏差交给超出两磁粒子投影的那部分角流。允许有独立于磁场的额外高阶读数；证明只在磁空间中用到**两粒子层**。

## 同一平面上的一组读数

实色窗采用[平面规范](projection.md#磁窗输入)，点端 $X^j(x)=\sqrt{2/g_R}\,s^j_x$。取
$$
     D(x)=\frac{(s_x^1)^2-(s_x^2)^2}{b_R},\qquad
     U(x)=\frac{2s_x^1s_x^2}{b_R}.
$$
在同一层置 $x=0,\ y=\lfloor aR\rfloor e_1$，取
$$
 F_R=a^2 D(x)U(y)
       -a\alpha^2\big[X^1(x)X^2(y)-X^2(x)X^1(y)\big].               \tag{2}
$$
取固定切向光滑实窗 $\xi$，在零点邻域为一，在 $e_1$ 邻域为零，$\xi_a(z)=\xi(z/a)$。角变分给
$$
             \lim_R E[D_{\xi_a} F_R]=-e(a).
                                                                    \tag{3}
$$
确实 $D_{\xi_a}D(x)=-2U(x)$，$E U(x)U(y)\to K(ae_1)/2$。第二项的中括号给导数期望 $-2/a$。另一方面，$F_R$ 在每个正深度上的投影和全部两磁词渐近正交。具体地，若 $W_R$ 为任一第零层两磁窗乘积，则
$$
      \lim_R\langle [W_R], e^{-t H_R}[F_R]\rangle=0,\qquad t>0.
                                                                    \tag{4}
$$

先取窗彼此分开，时间为格距的整数倍。由[含磁腿的连通公式 (2)](../tensor/apply.md#结论)，$D,U$ 在这个配对中可换成
$\alpha(:\Phi_1^2:-:\Phi_2^2:)/2,\ \alpha\Phi_1\Phi_2$。纯二荷项是 $E D(x)U(y)=0$。在两个二次标签之间恰缩并一次所得的两粒子项正是
$\alpha^2 G(ae_1)[\Phi_1(x)\Phi_2(y)-\Phi_2(x)\Phi_1(y)]$，因此 (2) 消去其全部投影。$x,y$ 在此式只指相应的连续位置。窗重叠时将它们分成小胞，删掉同胞和相邻胞的两腿积。删项的第零层二阶范数总和趋零，因格点磁二点向内的幂次可取 $\sigma'<2$，平面上边长 $\epsilon$ 的磁窗四阶范数至多 $C\epsilon^{2-\sigma'/2}$，共只有 $O(\epsilon^{-2})$ 个近胞对。用下节的正深度范数控制另一侧即可。

## 点读数所需的固定负矩

有与 $a$ 无关的常数使
$$
       \limsup_R
         \left\|(1+aH_R)^{-4}\mathbf1_{\{T>0\}}[F_R]\right\|^2
                                       \le C_N .                   \tag{5}
$$
这里先固定 $a$ 再送格距。说明统一性。对 $D(x)U(y)$ 的反射平方，在两层间距 $\lfloor uaR\rfloor\ge1$ 时四个点的最近距离可取
$l=\max(1,\lfloor \min(1,u)aR/4\rfloor)$。按[分离多点 (1)](../twoplane/envelope.md#分离多点)取
$B(l)=\max_{r\le l}(r/l)^2 b_r$，得
$$
          \langle a^2 D(x)U(y),T^{\lfloor uaR\rfloor}
                              a^2 D(x)U(y)\rangle_{\rm OS}
                       \le C_N a^4 [B(l)/b_R]^4 .
$$
实、虚部只需展开同号二荷再取绝对值。对给定 $u,a$，右侧上极限至多 $C_N(1+u^{-4})$。确实固定 $l/R\to d>0$ 时，对 $r/R$ 离零的部分用分离核上界
$b_r/b_R\lesssim R/r$ 的极限形式；$r/R<\epsilon$ 的部分由 $2>\sigma$，先送 $R$ 再送 $\epsilon$ 后消失。因此 $\limsup B(l)/b_R\le C/d$。两磁项的反射平方同理由该多点界的普通腿版本及 $G$ 的极限控制。谱单调性处理非整步，给出 (4) 所需的界和时间连续性。

对每个固定 $a$，积分 $u$ 时可先用
$C_{a,C_0,\sigma,N}(1+u^{-4\sigma})$
控制二荷项，普通项可取 $C_{a,\sigma'}(1+u^{-2\sigma'})$。在 $uaR<1$ 时分别按原点上界 $O(a^4/b_R^4)$ 和 $O(a^2/g_R^2)$，仍有相同的幂界。乘 $u^7 e^{-u}/\Gamma(8)$ 后可积，所以先用此界传递，再用前述与 $a$ 无关的上极限，得到 (5)。左侧不计 $T$ 的零特征空间。

## 超出两磁投影的谱

取实偶光滑紧支函数 $\psi$，积分为一，支撑在充分小的零点邻域。对 (2) 的两个位置，[角作用的实时间传递](pulse.md#允许单层范数发散的测试)允许 $\psi_a(t)=a^{-1}\psi(t/a)$。确实位置间隙及到角窗变化区的间隙同时放大 $a$，可直接取物理格距 $1/(aR)$ 使用该页论证。由 (3)，
$$
        \left\langle b_R(\xi_a),\widehat\psi(aH_R)[F_R]\right\rangle
                                \longrightarrow -e(a)/2 ,
                                                                    \tag{6}
$$
其中 $b_R(\xi_a)$ 表缝流向量。展开 (6) 为以下两向量的配对，
$$
   V_R=(1+aH_R)^{-4}\mathbf1_{\{T>0\}}[F_R],\qquad
   W_R'=(1+aH_R)^4\widehat\psi(aH_R)b_R(\xi_a).
$$
第一项由 (5) 控制，而且对一切 $e^{-tH_R}[W_R]$，$t>0$，配对趋零。只需将 $(1+aH_R)^{-4}$ 写作正时间积分并用 (4)。这组测试的 Gram 极限在两色各一粒子的空间稠密，因为平面磁窗张成单粒子空间，$e^{-tH}$ 有稠密的像。第二项的极限范数平方由[缝流谱](mass.md#缝流的反射谱)给出，先在有界能量带作连续函数逼近，再用负矩和 $\widehat\psi$ 的快速下降控制尾部。它在上述磁空间里的投影平方由[磁投影 (3)–(4)](projection.md#缝流作为广义向量)及[壳积分 (4)](bound.md#可容许的历史增长)恰为相同公式中将 $d\rho$ 换成 $dM/(8\pi)$。

因此在 (6) 第二向量中先减去任意有限个两磁测试的线性组合，Cauchy 后取极限，再对组合取下确界，得
$$
 e(a)^2 \le C_N
      \int d\rho_{\rm ex}(M)\int\frac{d^2k}{(2\pi)^2}
      |\widehat{\xi_a}(k)|^2
       \frac{|k|^2}{2\Lambda_M(k)}
       (1+a\Lambda_M(k))^8|\widehat\psi(a\Lambda_M(k))|^2 .
$$
按 $k'=ak$ 换元，右边内积分至多 $C_{N,p}\, a (1+aM)^{-p}$，即得 (1)。
