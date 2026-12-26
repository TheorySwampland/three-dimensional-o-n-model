# 线磁场的逐点相对响应

**研究推导，待复核。** 对一条长 $s$ 的确定线，平均自旋的方差可以远大于体窗单位 $a_s^2$。即使如此，在该线上施加总量 $c/a_s$ 的场，每一处的磁化仍与线性近似可比。结论容许已有任意非负正交场和任意逐点振幅削弱。关键量是三枚标签的直径，故比[单簇四阶矩](line.md)所需的指数更松。

## 一枚外腿的相对误差

在任意有限铁磁 XY 图上，设 $X_i=p_i\cos\theta_i$，$Y_i=p_i\sin\theta_i$，作用为
$$
    \sum_{ij}J_{ij}(X_iX_j+Y_iY_j)+\sum_i h_i X_i+t\sum_i\lambda_iY_i ,
       \qquad 0\le p_i\le1,\qquad h,\lambda\ge0 .
$$
记 $K(i,j)=\langle Y_iY_j\rangle_{h,0}$，$m_x(t)=\langle Y_x\rangle_{h,t\lambda}$。给点集任一度量 $d$，取非增的核上界 $K(i,j)\le g(d(i,j))$。定义
$$
   B=\sup_{k\in\operatorname{supp}\lambda}
       \sum_{i,j}\lambda_i\lambda_j
               g\left(\tfrac12\max\{d(k,i),d(k,j)\}\right).
$$
则对所有 $x$ 及 $t\ge0$ 同时有
$$
 \boxed{\begin{aligned}
   \frac{t K(x,\lambda)}{1+t^2B/2}&\le m_x(t)\le t K(x,\lambda),\\
     (1-3t^2 B/2)K(x,\lambda)&\le m'_x(t)\le K(x,\lambda).
 \end{aligned}}                                                      \tag{1}
$$
$x$ 可以在线上，也可以远离整条线。非负加权的外腿亦可直接求和。

先说明[单点谱表示](../../lee/response.md#单点谱表示)允许现有的正交场。以 $Y$ 为第一轴，$X$ 为第二轴，将该文的稳定多项式限制到
$$
                      z_i^\pm=t\lambda_i\pm\mathrm i h_i .
$$
振幅 $p_i$ 可先吸入场和边强，并将单点对数导数乘回 $p_i$。先设所有 $p_i,\lambda_i>0$。限制后各变量仍在右半平面，实部只由 $t\lambda_i$ 决定。因多项式同时交换 $z^+,z^-$ 及同时反号均不变，所得多项式实且偶，单点的两偏导之和除以多项式为实奇有理函数。其实部在右半平面非负，与原证明相同。代入后最高次项不因加入常数而改变，故此有理函数在无穷远为 $O(1/t)$。截断多项式在 $t=0$ 的值收敛于正配分函数，取充分高截断即可归一。按相反极点配对、取截断极限，再容许零系数，得到
$$
  \frac{m_x(t)}t=\int\frac{d\rho_x(y)}{1+t^2 y},\quad
  \int d\rho_x=K(x,\lambda),\quad
  6\int y\,d\rho_x=-\kappa_h(Y_x,Y_\lambda,Y_\lambda,Y_\lambda).
                                                                    \tag{2}
$$
这里 $\rho_x$ 为非负测度，支于 $[0,K(\lambda,\lambda)/2]$。这一支撑界可以很差，以下只用一阶矩。

固定三枚 $\lambda$ 标签 $i,j,k$，容许重复。以最近一对为 $i,j$，其余标签为 $k$。按[横向正关联](../arm/vacuum.md#路径对平方泡图的影响)，
$$
       \langle Y_xY_iY_jY_k\rangle_{h,0}\ge K(x,k)K(i,j).
$$
因此负累积量至多为 $K(x,i)K(j,k)+K(x,j)K(i,k)$。右边的两条内部边 $jk,ik$ 都至少有三标签直径的一半。按 $x$ 的搭档求和，每个指定搭档位置至多付一次 $B$，从而
$$
        -\kappa_h(Y_x,Y_\lambda,Y_\lambda,Y_\lambda)
                             \le 3B K(x,\lambda).
$$
对 (2) 用 Jensen，再用 $(1-u)/(1+u)^2\ge1-3u$ 即得 (1)。此处只在 $t=0$ 的图上使用正关联。对 $x$ 与最近标签的距离没有任何要求。

## 比磁维数更分散的点权

在三维 $\beta_\chi$ 自由 XY 中假设[非零全格距极限](../normalization.md)，记 $G_\infty(i,j)=\langle X_i X_j\rangle$ 为全格未削弱零场核，$a_s^2=G_\infty(0,se_1)$，$a_s$ 正则变化，指数 $-\Delta$。任意有限子图、任意弱化、非负纵场均有 $K\le G_\infty$。设
$$
     \sum_i\lambda_i\le A,\qquad
     \sup_x\lambda(Q_l(x))\le A(l/s)^d\quad(1\le l\le s),\qquad
                                     d>\Delta .
$$
此处 $Q_l(x)$ 是最大范数球。则上节可取
$$
                             B\le C_d A^2 a_s^2.                     \tag{3}
$$
确实，取 $\Delta<b<d$，按[格点二点幂界](../normalization.md#由格点直接取低维磁迹)，半径 $l/2$ 以远的核至多 $C_b a_s^2(s/l)^{2b}$，$1\le l\le s$。固定 $k$，按两标签距 $k$ 的较大距离分二进壳，每壳两标签总质量至多 $C A^2(l/s)^{2d}$。重合处按 $l=1$ 计算，超过 $s$ 的部分一次估计，求和即得 (3)。

特别，任何连续 $s$ 层中每层最多取一点、每点权至多 $1/s$ 的线均有 (3)，取 $d=1$ 即可。对所有这些线、所有背景与所有 $x$，
$$
    \left\langle Y_x\right\rangle_{h,(u/a_s)\lambda}
        \ge \frac{u}{1+C u^2}\frac{K(x,\lambda)}{a_s},
                       \qquad u>0 .                                \tag{4}
$$
即使 $K(\lambda,\lambda)/a_s^2$ 发散，式 (4) 仍有固定常数。初始 $h=0$ 时可旋转到第一色，并以 Ward 记 $K_{t\lambda}$ 为场垂直方向的核。若 $K(x,\lambda)>0$，则
$$
           0\le 1-\frac{K_{t\lambda}(x,\lambda)}{K(x,\lambda)}
                                    \le C t^2 a_s^2 .
$$
这里是相对误差，允许该点的初始磁响应很小。

## 内端有线段时的 Ward 下界

取[有孔盒](ward.md#内外两组场)的 $\Omega=Q_L(x)\setminus S$，内外端均为正钉扎，诱导的第一色场分别为 $u,v$，$W_L$ 为无孔正钉扎盒的中心磁化。设 $x\notin S$，而 $S\cap Q_{C_0 s}(x)$ 在某一坐标投影中包含连续 $s$ 张面，每面取一个点。这一条件例如由沿孔中一条起点距 $x$ 至多 $s$、终点距 $x$ 至少 $3s$ 的最近邻路得到，取该路首次离开 $Q_{2s}(x)$ 的前段。则
$$
       \boxed{\qquad
          (K_{u+v}u)_x\ge c_{C_0}a_s-W_L .
       \qquad}                                                     \tag{5}
$$
事实上，在全格自由态、选定的线上取等权 $\lambda$。由于线点到 $x$ 的距离至多 $C_0s$，有 $G_\infty(x,\lambda)\ge c a_s^2$。由 (4) 在充分大自由耗尽图中向线加总量 $1/a_s$ 的第一色场，$x$ 点磁化至少为 $c'a_s$。再将内外沿全部正钉扎，由 Ginibre 磁化只升。最后用[内外两组场的差](ward.md#内外两组场)即可。

例如 $L$ 为[标准柱曲率](../charge/soft.md#一臂与软场)的纪录，$T=T_L$。对任意 $0<b<\Delta$，只要 $s\le c L(1+T)^{-\theta/b}$，由 $W_L\le C a_L(1+T)^\theta$ 和正则变化，便有 $(K_{u+v}u)_x\ge c' a_s$。相对于只保留一个钉点，这里把二点单位 $a_s^2$ 提高到磁化单位 $a_s$。仍需和外边界响应比较，未得 $s$ 为 $L$ 固定比例时的统一下界。
