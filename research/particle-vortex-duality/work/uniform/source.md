# 从单个冻结温度传递带荷复源

**研究推导，待复核。** 采用[把目标参数放在上端的规则格](moment.md#上端放置和可见的矩)，$b$ 为所需冻结温度，$M=M(b)\asymp1/R$。$c=b-\delta$ 是真实模型的 Maxwell 参数，$\delta=12 K/(2\pi^2v^2)$，只要 $v/R\to\infty$ 和 $\lambda v^2\ge L_0$。

## 定量传递

$t,h$ 均为支在 $Q_{CR}$ 的实边窗，$\|t\|+\|h\|\le C\sqrt R$。令
$$
     G_v(q;t+ih)=[q;e^{(t+ih,X)}]_v,\qquad
     G_b^{\rm V}(q;t+ih)=[q;e^{(t+ih,N)}]_b^{\rm V}.
$$
磁窗权 $w$ 和实源的支持按[带荷温度导数](window.md#结论)。若在目标冻结端 $b$ 有
$$
                  \mathcal B_{b,j}(e^{(t,N)})\le K_j,              \tag{1}
$$
即扩大一个固定倍数的盒，在实源 $2t$ 下假设真空及至多 $4j$ 个普通单位标签的磁窗总质量有界，则
$$
  \boxed{\begin{aligned}
    \sum w \,|G_v(q;t)-G_b^{\rm V}(q;t)|
                       &\le C_j(R/v)^2,\\
    \sum w \,|G_v(q;t+ih)-G_b^{\rm V}(q;t+ih)|
                       &\le C_j R/v .
  \end{aligned}}                                                  \tag{2}
$$
若仅要真空，取 $j=0$。实源为零时 (1) 由磁配对自动成立，[真空特征函数](phase.md#结论)有更强的平方误差。

## 实轴上先沿温度移动

由[实母函数矩阵序](bracket.md#冻结矩阵的序)，(1) 沿 $[c,b]$ 同样有界，盒单位在全段可比。由[带荷整窗温度导数 (1)](window.md#结论)，
$$
          \sum w\,(G_b^{\rm V}(q;t)-G_c^{\rm V}(q;t))
                                 \le C_j \delta M^{-2}.
                                                               \tag{3}
$$
另一方面，[软模型夹逼](bracket.md#记号与结论)给
$$
     G_c^{\rm V}(q;t)\le G_v(q;t)
            \le e^{(t,Ut)/2}G_b^{\rm V}(q;Dt),\qquad
     D=c\big(cI+uTT^\mathsf T/(2\pi^2)\big)^{-1},\quad U=c(I-D).
$$
有 $(t,Ut)\le C R/v^2$，$g=(D-I)t$ 满足 $\|g\|\le C\sqrt R/v^2$。尽管 $g$ 不必紧支，高斯支配按 $\ell^2$ 连续传到热力学极限。估计
$$
  \sum w\,|G_b^{\rm V}(q;Dt)-G_b^{\rm V}(q;t)|
    \le \left(\sum w\,G_b^{\rm V}(q;2t)\right)^{1/2}
       \left(\sum w\,[q;|e^{(g,N)}-1|^2]_b^{\rm V}\right)^{1/2}.
$$
第二个因子至多 $C_j\sqrt{\log(2+R)}\,\|g\|$。确实 $(g,N)/\|g\|$ 的带权尾质量至多 $C_j\min\{1,R^{C_j}e^{-a x^2}\}$，分别用[磁窗总质量](magnetic.md#盒单位与热导数)和高斯支配。因 $\|g\|\sqrt{\log(2+R)}\to0$，分段积分即得。第一因子由 (1) 有界，故偏移代价和额外高斯因子都可收入 $C_j\delta M^{-2}$。于是 (3) 同样控制 $G_v-G_c^{\rm V}$ 的带权和，证明 (2) 第一行。

## 复轴移位保留和差核

对[两份满足和差正性的律](moment.md#任意两份有和差正性的律)，记 $z=t+ih$。在核中取
$$
     A=(q,e^{(\bar z,\cdot)/2}),\quad
     B=(q,e^{(z,\cdot)/2}),\quad
     C=(-q,e^{-(z,\cdot)/2}).
$$
三个对角都是 $G_1(q;t)\phi_2(h)$，$K(B,C)=G_2(q;t)\phi_1(h)$，且 $K(A,B-C)=G_1(q;z)-G_2(q;z)$。因而
$$
 \begin{aligned}
   |G_1(q;z)-G_2(q;z)|^2
      &\le 2G_1(q;t)\phi_2(h)
          \big(G_1(q;t)\phi_2(h)-G_2(q;t)\phi_1(h)\big).
 \end{aligned}                                                    \tag{4}
$$
这里 $\phi_i$ 是**未倾斜真空**的特征函数。对软模型与冻结 $c$、冻结 $b$ 与冻结 $c$ 分别使用。[真空相位比较](phase.md#结论)或[整窗温度总变差](energy.md#结论)给 $\phi_2(h)-\phi_1(h)\le C\delta M^{-2}$。$G_1(q;t)$ 的带权和已知有界，(3) 及其软模型版本控制实轴差，用 Cauchy–Schwarz 求和得第二行。

若对有限组实线积分，(1) 在实系数开域的每个紧子集上一致成立，则在相应复管域的紧子集上，任一固定阶源导数的带权绝对误差同样至多 $C_jR/v$。对每份表用固定小多圆的 Cauchy 公式，再求带权和。源可与磁标签任意重合，导数给实际格点接触。在没有实指数界时，[有限阶矩方法](moment.md#上端放置和可见的矩)所需标签数较少。
