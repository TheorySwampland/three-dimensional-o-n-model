# 一侧二荷源的两个对称极点给出同臂二访

**研究推导，待复核。** 取[双臂末图的有序内桥](ordered.md)的全部条件，特别是 W 及[双弱端放大](../frame/zoom.md#结论)以后的直接桥稀疏。三维零场最近邻、固定有限 $N\ge3$、原温度偶周期极限、内端 $3/2<\rho<2$ 的宽二荷纪录。用 $A_i,B_i,C_i$ 表[调零公式](../frame/zero.md#单臂与双臂)中的系数，均对同一积分为一的光滑非负终窗 $f$ 定义。$i$ 在紧盒 $I$，连续非负光滑钟 $\phi$ 与 $I$ 分离，$f$ 与二者分离。格点计数乘 $r^{-3}$ 记为 $d\ell$。

## 结论

给 $p_i=V(i,f)/\sqrt{g_r}$，记
$$
       U_i=\int\phi(y_j)G(y_i-y_j)p_j\,d\ell(j),\qquad
       W_{ij}(f)=\frac4{m b_r^2}\int
                   (T_{i\to j}^1+T_{i\to j}^2)
                      \,d\Pi_{(w,f),(w',f)} .
$$
$T_{i\to j}^a$ 为从外端往终窗读取的有序实际时间，$m=\|\Pi_{(w,f),(w',f)}\|$。则
$$
  \boxed{\quad
       \int_I\left|\,
         \int \phi(y_j) W_{ij}(f)\,d\ell(j)
                     -2\alpha C_i U_i\,\right|d\ell(i)\to0 .
          \quad}                                                     \tag{1}
$$
这次两处标记同在一臂上，另一臂也去 $f$。没有假定 $C_i=A_i$，也没有要求 $m$ 与两臂各自的磁质量之积可比。以下 $\simeq$ 指按 $d\ell(i)$ 的一次绝对均值相差趋零，读整函数时先用固定系数。

## 加正二荷后仍只有有限磁阶

写 $b=b_r,\ g=g_r$，取任一固定 $\gamma>0$，令
$$
 \begin{gathered}
     D=\int\phi(y_j) z_j^2/b\,d\ell(j),\qquad
     Q=\langle D\bar z_f^2\rangle/2,\qquad
     K_i^\phi=\int \phi(y_j)K(y_i-y_j)\,d\ell(j),\\
     E=\exp\{\gamma D+u z_f+v\bar z_f-uvV(f,f)-\gamma v^2 Q\},\\
     X=u p_i,\qquad Z=X+2\gamma\alpha U_i v,\qquad
     (L_0,L_1,L_2)=(1,z_w/\lambda,z_w z_{w'}/m),\qquad
                        \lambda=V(w,f),\\
     M=\langle\bar z_i E\rangle/\sqrt g,\qquad
     P_k=\langle L_k\bar z_i^2 E\rangle/b,\qquad k=0,1,2 .
 \end{gathered}
$$
这里 $Z$ 是源参数的线性式，两个磁方向用 $z=s^1+\mathrm i s^2$。取 $\phi$ 非零，故 $K_i^\phi,U_i$ 有统一正上下界。

沿正射线 $(u,v)=(a t,d t)$，$a,d>0$，未插任何固定腿的 $\langle E\rangle$ 趋一。事实上按[单侧源的共表配法](heat.md#从末图传回的两份系数)，每个系数是原图上若干条 $f,f$ 桥的质量，其中每枚 $D$ 给一条桥的一次时间。按[逐桥追加](../nullcone/full.md#结论)均取积，得去指数前的高斯极限。也可只取二、四次，去指数前在 $t^2$ 的根参数平方和趋零。按[单侧热算子的稳定性](heat.md#保留稳定性与两种符号)，逐次插入两枚 $\bar z_i$ 和两根正外腿，去指数后的各极限 $M,P_0,P_1,P_2$ 次数依次至多为一、二、三、四，只需先有相应次数以内的系数上界。理由同[原点幂交错](marker.md#一枚格点二荷至多留下三项)，每次原点阶下降至多增加一枚非消失根参数，余下因子仍给公共高斯指数。去指数前的系数非负，在共同正射线上控制即可延到复紧集。再从各正射线极化取得总次数。对 $\Re u,\Re v>0$，有
$$
         \Re(P_0\overline M)\ge0,\qquad
         \Re(P_1\overline {P_0})\ge0,\qquad
         \Re(P_2\overline {P_1})\ge0.                              \tag{2}
$$
各式均在有限图由对数导数得到，允许两方向取闭边界。

以下每次只差最高次数的纯 $v$ 项未先有界。说明统一处理它的方法。设某一行该系数无界，在所取格点列上除以它的绝对值再用上述次数论证。由于未经高斯修正的系数非负，且低阶已控制，则该行极限为 $v^d$，$d$ 为相应总次数。前一行在 $u$ 固定正实，$v=0$ 时若为严格正数，则令 $v$ 小且 $\Re v^d<0$，与 (2) 矛盾。对 $P_1,P_2$，前一行在 $v=0$ 的极限将分别是 $\alpha X^2+\gamma K_i^\phi$ 及 $B_i X$，$B_i$ 有正底。对 $P_0$ 的前一行是 $M$。这项论证也适用于在一次均值误差逐项趋零的格点列上逐次抽取。

## 第一处极点以前

以下量写在所取格点列的聚点上，位置相关系数一律表示相应极限。由荷平衡及[一枚二荷的磁链](../tensor/apply.md#结论)，
$$
   M=Z,\qquad
   P_0=\gamma K_i^\phi+
          \alpha X^2+4\gamma\alpha^2 U_i X v+\gamma^2 a_i v^2 .    \tag{3}
$$
确实 $M$ 的一次项中，$\bar z_i$ 接 $z_f$ 给 $X$，经一枚 $D$ 到 $\bar z_f$ 给 $2\gamma\alpha U_i v$。$P_0$ 常数项来自一枚 $D$，$uv$ 项由[转动前无弱端的式子](ordered.md#一枚弱端的不同配法)中一条磁对经过两处给出，真空部分已消。未归一配分的非负系数及 (2) 如上保证 $a_i$ 有界。

有 $a_i=4\alpha^3 U_i^2$。先证上界，取 $v=\mathrm i t$，令 $Z$ 从右半平面趋于零。此处 $X=Z-2\gamma\alpha U_i v$ 仍有正实部。$P_0/M$ 的实部非负要求
$$
          \gamma K_i^\phi-
             \gamma^2(a_i-4\alpha^3 U_i^2)t^2\ge0
                                 \quad(t\in\mathbb R).
$$

反向用未扣除的原图系数
$$
       \frac1{4b}\langle\bar z_i^2 D^2\bar z_f^2\rangle
                    =a_i+K_i^\phi Q+o(1).
$$
右式按有限图中 $a_i=\gamma^{-2}[v^2]P_0$ 的定义写。左式放开两处正二荷距离小于 $\epsilon$ 的部分仍是下界。固定间隙下，按[分离磁链与普通窗](../offdiagonal/window.md#结论)，左式中的两个位置 $j,k$ 给出的极限密度为
$$
       \tfrac12\left[K(y_i-y_j)\alpha p_k^2+
                     K(y_i-y_k)\alpha p_j^2\right]
               +4\alpha^3G(y_i-y_j)G(y_i-y_k)p_j p_k .
$$
前两项是一对二荷自成真空，末项由一条磁路先后为 $j,i,k$ 或反序得到，两个正二荷不能直接相接。这里仅涉及与 $i$ 分离的核，故先取格距极限再去掉 $\epsilon$，积分所得为 $K_i^\phi Q+4\alpha^3 U_i^2$ 的极限。不必对 $K(y_j-y_k)$ 作局部平方可积的假设。结合上界得到
$$
                   P_0=\alpha Z^2+\gamma K_i^\phi .                \tag{4}
$$
在 (3) 及这一下界中，只需在 $j,k$ 求和时按每个固定 $\epsilon$ 作分离极限。普通磁端的两枚均在 $f$，相互接近时可按[带窗的逐腿界](../offdiagonal/window.md#把窗当作单腿)先去掉碰撞，或按所引分离磁链的窗口版本直接使用。

## 一枚正外腿

低至三次的可能项由正负荷的数目决定。未放 $D$ 时，一次项是 $B_i X$，三次项经高斯修正为 $\alpha X^2 v$，见[单臂调零 (3)](../frame/zero.md#四个读数的前导系数)。放一枚 $D$ 后的一次项一致有界，由[单外腿的分离估计](../frame/filter.md#正常化与两枚固定二荷)。三次项 $uv^2$ 经高斯修正后恰是 $4\gamma\alpha^2 U_i X v^2$ 对应的项，误差在 $i$ 一次均值趋零。

核对最后这一项。在[一枚外腿的分解 (4)](ordered.md#一枚弱端的不同配法)取 $\theta=0$。未经过标记的弱臂给 $vP(x)$，故贡献所写三次项。另有只切 $i$ 的弱臂，和只切 $j$ 的一条内桥，给
$$
       \frac{2}{\lambda b^2}\int T_i^1 T_j^2\,
                           d\Pi_{(w,f),(f,f)} .
$$
把 $j$ 对 $\phi$ 积分，按[额外内桥的一访 (1)](../arrival/mark.md#结论)可换成 $B_i p_i Q$，恰由热高斯因子消去。此处可在 $i$ 上取绝对误差求和，因为弱桥读数允许是
$\int \epsilon_i T_i^1\,d\ell(i)/b$，任意 $|\epsilon_i|\le1$。若该文需要共同大窗在标记区有正底，可用大窗支配原端窗，真实终点比在弱臂上有界，内桥用该文的不同窗版本。接入同一条弱臂的两枚标记只给一次项。

只余纯 $v^3$ 的系数，前述除回论证保证有界。总结为
$$
             P_1=vP_0+B_i Z+d v+e v^3 .                           \tag{5}
$$
$d,e$ 实，不预设符号。取 $v=\mathrm i T$，此时 $Z$ 可在右半平面任取。$P_1/P_0$ 的实部非负，故在 $Z=\pm\mathrm i a$，$a=\sqrt{\gamma K_i^\phi/\alpha}>0$，实留数非负。直接从右侧水平趋近，两式即为
$$
          \frac{B_i}{2\alpha}
                     \ \pm\ \frac{dT-eT^3}{2\alpha a}\ge0 .
$$
因 $T$ 可任取实数，$d=e=0$。

## 两枚正外腿

不放 $D$ 时，用[两臂与一枚二荷](azimuth.md#结论)，有 $A_i+C_i Xv+\alpha X^2 v^2$。放一枚 $D$ 时，只需算 $v^2,uv^3$ 的两项。在[两臂的分离式 (2)](ordered.md#结论)对 $j$ 积分，再消去额外热高斯的一次项 $\gamma v^2 Q$ 所乘的无热式。所得贡献恰为
$$
   \gamma v^2\left[K_i^\phi+
             \int\phi(y_j)W_{ij}(f)\,d\ell(j)
                 +4\alpha^2 U_i Xv\right] .                        \tag{6}
$$
其中 $Q_j=\langle z_j^2\bar z_f^2\rangle/(2b)\to\alpha p_j^2$ 取逐格一致，故 $A_i,C_i$ 处分别抵消。所有系数有界，误差按 $i$ 一次均值读取。纯 $v^4$ 的系数仍用 (2) 保证有界。至此各行所需的界均已在使用前一行之后依次取得。

用 $Z$ 重新整理，可写成
$$
     P_2=v^2P_0+C_i vZ+A_i+e_2 v^2+e_4 v^4,\qquad
        e_2=\gamma\left[
              \int\phi(y_j)W_{ij}(f)\,d\ell(j)-2\alpha C_i U_i
                          \right]                                  \tag{7}
$$
于聚点上成立。现在仍取 $v=\mathrm i T$，$T>0$。分母 $P_1$ 在 $Z=\mathrm i z$ 的两根由
$$
                 T(\gamma K_i^\phi-\alpha z^2)+B_i z=0
$$
给出。两根实而异号，$T\to\infty$ 时分别趋向 $\pm a$。$P_2/P_1$ 在这两根的留数都要非负，即
$$
      \frac{A_i+(B_i-C_i)T z-e_2 T^2+e_4 T^4}
                 {B_i-2\alpha T z}\ \ge0 .
$$
分母异号，分子中一阶以下一致为 $O(T)$。先得 $e_4=0$，再得 $e_2=0$。

由[分离格点上界 (3)](pinned.md#两枚互离标签)，$W_{ij}(f)$ 有统一界，它的路径可用 $-2i,+2j$ 的同号外腿表读取。故若 (1) 不成立，可在正体积的格点集上限于误差有正底，另让上述所有固定阶的一次均值误差逐项趋零。沿其取聚点与 (7) 矛盾。这证明 (1)。
