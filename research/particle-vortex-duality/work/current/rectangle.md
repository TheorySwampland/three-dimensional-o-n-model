# 一个立方体转角迫使四个分离的流有正读数

**研究推导，待复核。** 在[统一约定](start.md)下先固定任意 $0<\beta<\infty$。下面的常数不依赖温度，故允许格距列上齐次调温。结论是一个原格不等式，不需共形、壳预测或任何流矩上界。已有[六片实相位法](../../../ising-to-o-n/work/non-gaussianity/contact/phase.md)用平移解析延拓得到特征函数下界。这里把远磁点放到体对角线上，改用两张互相垂直的坐标镜面，直接保留**四个严格分离的流**。

## 六片与四个像

令 $g(n)=G(ne_0)$，取 $R\in16\mathbb N_{>0}$。取光滑偶函数 $\lambda$，在 $[-1/8,1/8]$ 为一，支于 $[-1/4,1/4]$。写
$$
 \xi(x)=\prod_{k=0}^2\lambda(x_k),\qquad
 u_{j,\pm}(x)=\mathbf1_{\{\pm x_j>0\}}\partial_j\xi(x)e_j,
 \qquad u^{(r)}(x)=r^{-1}u(x/r).
$$
每个 $u$ 光滑。令 $r=aR$，$A=A(u^{(r)})$ 为[逐键积分](start.md)。六片之和为 $d[\xi(\cdot/R)]$，此处括号内自变量是格点。对每片取 $i=j+1\bmod 3$。两张坐标反射面按格点坐标为
$$
 H:\ x_i=R/2,\qquad K:\ x_j=\pm R/16 .
$$
以下也以 $H,K$ 指相应反射。边表随有向边搬运，翻向变号。写 $\mathcal R=\{1,H,K,HK\}$，$j(B)=\sum_b B_b j_b$。四片 $DA$ 的支撑两两分离，距离至少为 $R/8-O(1)$。对充分大 $R$ 有
$$
 \boxed{\begin{aligned}
 Q_R&=\left\langle\prod_{D\in\mathcal R}j(DA)\right\rangle
     =\mathbb E_0\prod_{D\in\mathcal R}(n,DA)
     \ \ge\ \frac1{2\cdot6^4}\left(\frac{g(3R)}{g(R/8)}\right)^4,\\
 1-\chi(\pi A)&\ \ge\ \frac1{16\cdot18^4}
                \left(\frac{g(3R)}{g(R/8)}\right)^4 .
 \end{aligned}}                                                       \tag{1}
$$
每行六片的左端各自相等，由立方对称性可任选一片。第一行是完整四点矩，未对截断四点给号。第二行的相位保持有限，所给下界不会因为稀有大值在弱极限中丢失。

## 两次反射

取 $x=0$，$y=R(1,1,1)$，$P=\bar z_x z_y$。以 $V$ 表示只读本片的实函数，对它作几何反射记为 $DV$。第一次沿 $H$ 隔开 $y$ 与 $x,V$，第二次沿 $K$ 隔开 $x,Hx$ 与 $V,HV$。由[反射正性](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)得
$$
 \begin{aligned}
 |\langle PV\rangle|^2
 &\le g(R)\langle \bar z_x z_{Hx}\, V(HV)\rangle ,\\
 |\langle PV\rangle|^4
 &\le g(R)^2\langle\bar z_x z_{Hx} z_{Kx}\bar z_{KHx}\rangle
                       \left\langle\prod_{D\in\mathcal R}DV\right\rangle\\
 &\le 2g(R)^2g(R/8)^2\left\langle\prod_{D\in\mathcal R}DV\right\rangle .
 \end{aligned}                                                        \tag{2}
$$
最后一行用[复配对上界](../../../ising-to-o-n/work/loop/overlap.md)及 $g(|v|_1)\le G(v)\le g(|v|_\infty)$，四个磁点为边长 $R,R/8$ 的矩形。此处两个反射均可过格点。

取 $V=j(A)$。六项 $\langle Pj(A)\rangle$ 的和由角变分为 $-\mathrm i G(y)$。故至少一项模长不小于 $g(3R)/6$。代入 (2) 得第一行，四个支撑互离使[接触公式 (4)](start.md#扭转响应与角流的区别)只留单元块。

再取 $V=U_{\pi A}-1$。在源 $q=\delta_x-\delta_y$ 的整数流中六个相位因子 $w_A=\exp(\mathrm i\pi(n,A))$ 乘积恒为 $-1$。由
$$
 4=\mathbb E_q\left|1-\prod w_A\right|^2
   \le6\sum_A\mathbb E_q|1-w_A|^2
   \le72\max_A|1-\mathbb E_q w_A|
$$
知至少一片有 $|\langle PV\rangle|\ge G(y)/18$。右边四片的自旋权比乘积按不交支撑展开，得
$$
 \left\langle\prod_{D\in\mathcal R} DV\right\rangle
 =\mathbb E_0\prod_{D\in\mathcal R}(w_{DA}-1)
 \le \mathbb E_0 |w_A-1|^4\le 8(1-\chi(\pi A)).
$$
这里用 Hölder、对称性和 $|w_A-1|\le2$。代回即得 (1)。这也给出同尺度谱下界，因 $1-\chi(\pi A)\le\pi^2\mathbb E_0(n,A)^2/2$。

## 只用一次分离磁协方差选取短尺度

取任意 $a\downarrow0$ 的齐次自由态列，允许 $\beta_a$ 变化。设 $\Phi_a$ 各紧盒的二阶矩有界，且一对支撑正距分离的非负实磁窗在同一颜色的协方差有严格正下极限。则存在 $r_k\downarrow0$，使每个 $k$ 的两个 (1) 左端在同一再取列上的下极限均不小于同一个绝对常数 $c_*>0$。这里**每个 $r_k$ 固定后先送 $a\to0$**。若所比较的流读数本来有极限，则结论对这些极限本身成立。

证明如下。写 $z(a)=q_a/a^3$，取固定 $0<d<1$ 小于两窗的最大范数距离下确界。逐点上界给 $\liminf z(a)^2g_a(\lfloor d/a\rfloor)>0$。另一方面，对 $0<s\le d$，
$$
 \limsup_{a\to0}z(a)^2g_a(\lfloor s/a\rfloor)\le C s^{-3}.
$$
在固定盒的磁二阶矩里保留内部格点及其一范数距离不超过 $\lfloor s/a\rfloor$ 的所有伙伴，用逐点下界即可。于 $s_l=d64^{-l}$ 上对角抽取极限 $b_l$，则 $0<b_0\le b_l\le C s_l^{-3}$。有无穷多个 $l$ 满足 $b_{l+1}\le64^4 b_l$，否则与上界冲突。令 $r_k$ 依次取这些 $s_l/4$，在 (1) 取 $R=16\lfloor r_k/(16a)\rfloor$。因 $3aR<s_l$，$aR/8>s_{l+1}$ 最终成立，轴向单调性给所需的统一比值下界。若分离二点为纯幂，便可用每个充分小的 $r$。

**固定测试的读法。** 有限相位一行中，可直接把六片均改为 $A(u^{(r_k)})$，保留整数 $R$ 的磁点和两张反射面。对各固定 $k$，充分细的格距仍有全部间隙、准确的梯度和同样常数，故无需假设场紧性。四点一行若已知互离测试上的分布收敛，则镜面可换成物理极限位置 $r_k/2,\pm r_k/16$。原镜像测试在共同的互离小邻域中按 $C_c^\infty$ 收敛，分布的等度连续性足够。仅假定每组互离的固定乘积测试有极限时也一样，在四块固定紧支的 Fréchet 空间上逐槽用一致有界原理即可。若按中点定义原格流，线积分等于中点测试在该坐标上再作长度 $a$ 的对称平均，仍适用这个论证。

这个结论用于[临界非高斯列](start.md#一条可直接使用的临界列)不需任何附加假设。若给出有非零分离磁核的热列，也不必先使短距离返回某个已知 CFT。
