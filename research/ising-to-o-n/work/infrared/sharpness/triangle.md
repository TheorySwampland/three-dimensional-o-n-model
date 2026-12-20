# 折叠角流的三角矩阵与分层限制

沿用[角流方差](angle.md)的两条轴和柱上场。左端 $T$ 轴场为 $bL$，右端 $U$ 轴场为 $bR$，$b>0$，$Y$ 轴无场，其余场与这三轴正交。各边只许在同层或相邻两层。写 $p(i)$ 为层号，
$$
              d=b^2\,\mathbb E[(L\cdot Y)(R\cdot Y)]=b^2\gamma .
$$
截面 $k$ 位于第 $k$ 层和第 $k+1$ 层之间，只取两端严格分离的中间截面。记
$$
 X_k=j^T_{\mathbf1_{\{p>k\}}},\qquad
 Z_k=j^U_{\mathbf1_{\{p\le k\}}}.
$$
这里 $X_k,Z_k$ 是两个折叠后的实随机变量。$T$ 和 $U$ 的各自条件符号只用自己的振幅，不需对这两个变量作额外的联合抽样。

## 同一组截面上的全部交量

有
$$
                  \mathbb E X_k Z_l=
                  \begin{cases}
                    d & k<l,\\
                    0 & k>l .
                  \end{cases}                                        \tag{1}
$$
第一式见[角流方差 (2)](angle.md#折叠和交量)，相邻截面也适用。第二式先把两组投影还原到完整流，这一步用条件独立。对 $T,Y$ 平面只在第 $k$ 截面的右侧转动，左源未动，完整的 $U$ 角流也未动，故分部积分给零。这里不需要对角项的值。

取任意 $m\ge2$ 个截面 $k_1<\cdots<k_m$，可相隔任意距离。则
$$
 \begin{aligned}
  \pi\left(\sum_a \mathbb E X_{k_a}^2\right)^{1/2}
     \left(\sum_a \mathbb E Z_{k_a}^2\right)^{1/2}
    &\ge d\sum_{l=1}^{m-1}\frac{m-l}{l}
      \ \ge\ c\,d\,m\log m .                                         \tag{2}
 \end{aligned}
$$
确实，取矩阵 $H_{ac}=1/(c-a)$，对角置零。在 (1) 中与 $H$ 作内积，得到中间的和。其算子范数至多 $\pi$，因为 $H$ 是圆周上乘子 $\pm\mathrm i(\pi-t)$，$0<t<2\pi$，在前 $m$ 个指数函数上的压缩。非零 Fourier 系数由分部积分算出，符号随约定而定。对有限向量逐样本使用范数界，再用 Cauchy–Schwarz 得 (2)。同样的论证适用于不交且按顺序排列的截面组，组内分别对 $X$ 与 $Z$ 任取权重和为一的线性组合。

由[单截面方差 (5)](angle.md#非负的响应分解)，把 $T$ 的条件磁化记作 $M_i^T$，$U$ 的记作 $M_i^U$，包括振幅。若跨层耦合度有统一上界，令 $D$ 为上述 $m$ 个截面的两侧点集，则
$$
 c\, d\, m\log m
    \le \left(\sum_{i\in D}\mathbb E(M_i^T)^2\right)^{1/2}
        \left(\sum_{i\in D}\mathbb E(M_i^U)^2\right)^{1/2}
    \le b\left(\sum_{i\in D}u_i\sum_{i\in D}v_i\right)^{1/2}.             \tag{3}
$$
第一步也用了 $2M_iM_j\le M_i^2+M_j^2$；第二步由 $0\le M_i^T,M_i^U\le1$。这给出对数增益，不要求柱的反射对称。

还有一个逐截面的版本。设每层有至多 $A$ 个点、耦合度有界，$d>0$。令 $x_k=\|X_k\|_2,\ z_k=\|Z_k\|_2$。任取 $t\ge1$，满足 $x_k z_k\le td$ 的中间截面数至多
$$
                       C\log(2+ A/d)\,e^{Ct}.                         \tag{4}
$$
除去第一个和最后一个截面，由 (1) 和单截面上界，$c d/\sqrt A\le x_k\le C\sqrt A$。按 $x_k$ 作二进分组，每一组内若有 $m\ge2$ 个这样的截面，则 (2) 的左边至多 $2\pi mtd$，故 $\log m\le Ct$。于是对于[显著传输](../hodge.md#两个不同平面的整体旋转)的 $n$ 阶截面，任取固定 $\epsilon>0$，除去至多 $O_\epsilon(n^\epsilon)$ 个，均有
$$
                     x_k z_k\ge c_\epsilon d\log n .
$$
这一步用 $A/d\le C n\log(2n)$。

## 去掉比指定尺度更远的项

用[非负响应分解 (3)–(4)](angle.md#非负的响应分解)的 $B_{ij},C_{ij;k},P_{ij}$，先取 $T$ 轴。对每道截面写
$$
 \begin{aligned}
 B_x^T&=\sum_{p(i)=x,\ p(j)=x+1} J_{ij} B_{ij},\\
 D^T_{x;y}&=\sum_{p(i)=x,\ p(j)=x+1}\ \sum_{p(k)=y}
                         J_{ij}(C_{ij;k}-C_{ji;k}).
 \end{aligned}
$$
$U$ 轴同理。两个方向都按从左到右编号，$y$ 遍历整个有限柱。于是
$$
      \sum_y D^T_{x;y}=0,\qquad \sum_y |D^T_{x;y}|\le 2B_x^T .          \tag{5}
$$
确实，第一式用 $B$ 对称以及截面上 $\sum J_{ij}(P_{ij}-P_{ji})=0$，第二式用 $C,P$ 非负。对逐层函数 $f$，左端取零、只在中段变化，合并两向即得
$$
 \mathbb E (j_f^T)^2=
   \sum_x B_x^T(f_{x+1}-f_x)^2+
   \sum_{x,y}(f_x-f_{x+1})f_y D^T_{x;y}.                             \tag{6}
$$
右侧对 $f$ 加常数不变，左侧也只用到相邻差。所以即使给出未归零的曲线，也可以先整体减去左端值再用 (6)。右源相应减去右端值。

固定中段内任意 $l$ 道连续截面 $x=a,\ldots,a+l-1$，在层指标上令 $[y]$ 为 $y$ 到整数区间 $[a,a+l]$ 的最近点。取整数 $1\le r\le l/8$，定义
$$
 H_T(r)=\frac1r\sum_{x=a}^{a+l-1}
 \left[
   B_x^T+
   \sum_{y:\,|[y]-x|\le 3r+1}
        (1+|[y]-x|)|D^T_{x;y}|
 \right].
$$
同样定义 $H_U(r)$。则
$$
               \boxed{\qquad d\,l\le C\sqrt{H_T(r)H_U(r)} .\qquad}    \tag{7}
$$
这保留两种条件磁化分别的响应。离两端大于 $3r+1$ 的截面，只需要距该截面 $3r+1$ 以内的资料。靠近端点的截面，越过端点的层只按到端点的距离计。这里说的距离限于 $C_{ij;k}$ 中的指标，$C$ 的取值仍在原图上计算。

**证明。** 在整数线上取梯形 $F$，支在 $[0,3r]$，在 $[0,r]$ 从零线性上升到一，在 $[r,2r]$ 为一，在 $[2r,3r]$ 线性下降到零。取 $G(t)=F(t-r)$。对每个整数 $s$，取
$$
            f_y^s=F([y]-s),\qquad g_y^s=G([y]-s).
$$
只须计有限多个非零项。用 $\partial f_x=f_{x+1}-f_x$ 表示前差分。两组变化截面互不相交，故由 (1)，
$$
    -\mathbb E j_{f^s}^T j_{g^s}^U
       =d\sum_{x<y}\partial f_x^s\,\partial g_y^s .
$$
右侧的和非负。四段依次为 $f$ 升、$g$ 升、$f$ 降、$g$ 降。唯一的负项来自第一段与第四段。两段都触及所取区间时中间两段完整，若首末两段实际变化量的绝对值为 $c,e\in[0,1]$，这时的和为 $c+e-ce\ge0$。至少 $l-4r+1$ 个平移有四段完整，和为一。故对 $s$ 求和后左端至少为 $ld/2$。

用 (6) 控制各自平方和。固定 $x$，有 $\sum_s|\partial f_x^s|^2=2/r$，并且
$$
 \left|\sum_s\partial f_x^s f_y^s\right|
    \le \frac{1+2|[y]-x|}{r}\,
                     \mathbf1_{\{|[y]-x|\le3r+1\}} .
$$
超过该距离时两因子支撑不交。否则先取 $[y]=x$，望远镜得和为 $-1/r$，再用 $F$ 的 $1/r$ Lipschitz 界和 $\sum_s|\partial f_x^s|=2$。所以 $\sum_s\mathbb E(j_{f^s}^T)^2\le 2H_T(r)$。对 $g^s$ 同理，应用 Cauchy–Schwarz 即得 (7)。

## 多个尺度上的亏损

取 $r=1,2,4,\ldots\le l/8$ 求和。每个距离 $h=|[y]-x|$ 的权 $(1+h)/r$ 在 $3r+1\ge h$ 时的二进和一致有界。由 (5)，
$$
           \sum_r H_T(r)\le C\sum_x B_x^T .
$$
再用 Cauchy–Schwarz 得回 (3) 的连续截面版本。式 (7) 的附加信息是可以逐尺度检查亏损出现在哪里。例如在[自由盒异常的必要条件](../hodge.md#两个不同平面的整体旋转)中，取 $l$ 与 $n$ 同阶，$\sum_x(B_x^T+B_x^U)=O(n^2d/b_n)$。于是当 $r b_n/n\to\infty$ 时，$H_T+H_U$ 中的 $B$ 项为 $o(ld)$，其余两项之和至少为 $c ld$。特别是若能把两轴的
$$
             \sum_{x,y}(1+|x-y|)|D_{x;y}|
$$
各自控制在 $o(n^2 d)$，只需取 $r=\lfloor l/8\rfloor$ 即可排除该异常。这里没有证明这个一阶矩控制。
