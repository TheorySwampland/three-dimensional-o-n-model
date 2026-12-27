# 二维中平方速度消失时只能沿同一方向穿过

**实变量引理，研究推导待复核。** 用[相对大小固定的区间](annulus.md#陈述)的 $B,v,S,p,R,\gamma,\epsilon,H,\theta$，仍假定两份微分上界 (2)。现在只要求
$$
            B(x)=0\quad\Longrightarrow\quad x=0                    \tag{1}
$$
作为**矩阵**的零条件。允许 $B(x)x=0$ 有非零解。

## 在任意固定厚度的范围内

考虑一列子段 $J=[a,b]$，尺度 $h\to0$，有
$$
          0<c h\le R\le C h,\qquad
          h^{-1}\int_J\gamma\longrightarrow l\in(0,\infty),
 \qquad h^{-1}\int_J p^{-2}\to0,\qquad
          h^{-3}\int_J|v|^2\to0.                                  \tag{2}
$$
以 $s=h^{-1}\int_a^t\gamma$ 作参数，令 $X=h^{-1}\int_a^t v$。则可取子列，有单位向量 $e$，使
$$
 \boxed{\begin{aligned}
     X(s)&\longrightarrow s e,\qquad B(e)e=0,\\
     h^{-1} S(s)&\longrightarrow D_0-s B(e),\qquad
                     D_0e=0,\qquad D_0\ne0,\\
     h^{-1}R(s)&\longrightarrow\|D_0-s B(e)\|.
 \end{aligned}}                                                     \tag{3}
$$
收敛一致，末点随段长收敛，亦可把 $s$ 线性调到 $[0,l]$。特别，末行右边是**严格单调的一次函数**，斜率的模至少
$\mu=\min_{|z|=1}\|B(z)\|>0$。这给 $l\le (C-c)/\mu$。

## 证明

同[缩放及极限](annulus.md#缩放及极限)，取 $\tau=h(t-a), W=v/h^2,D=S/h$。只需 (2)，用 $\sup R\le Ch$ 代替原来的 $5h/4$。得到 $\sup|W|+\sup 1/(hp)\to0$，$X,D$ 在 $s$ 轴上一致收敛到 $X_*,D_*$，且
$$
 \begin{gathered}
        c\le\|D_*\|\le C,\quad |X_*'|\le1,\quad
        D_*=D_0-B(X_*),\\
           D_0 X_*-\tfrac12 B(X_*)X_*=0.
                                                                    \tag{4}
 \end{gathered}
$$
从而 $D_*X_*'=0$ 几乎处处。在任一固定正长的闭子段 $[u,w]\subset[0,l]$ 上仍有 $\int |W|\,d\tau\to w-u$，因为删去的 $p^{-2}$ 对整段已是小量。缩放误差的[两头上盖](annulus.md#不可能在零点内消去全部位移)在每个子段上仍成立，只须用距新端点的距离。

若 $D_*$ 在一点可逆，在一只正长的邻域上用[快方向估计](axis.md#结论)即矛盾。故它处处是秩一。取任意 $s_0$，单位核向量 $e_0$。在充分小的邻域，每个闭子段均有
$$
       w-u\le 2|\langle e_0,X_*(w)-X_*(u)\rangle|.
$$
又将标架与 $e_0$ 的偏差限为任意小，按[慢轴证明末段](axis.md#谱隙外的两向控制)，在更小邻域这个二可换成任意大于一的数。于是 $|X_*'|=1$ 几乎处处，并且 $e_0$ 方向的位移在第一只邻域严格单调。

在这一邻域将 $X_*(s)-X_*(s_0)$ 写成 $(x,y)$，取 $D_*(s_0)=\operatorname{diag}(0,\lambda)$。由 (4)，位移 $z=(x,y)$ 满足 $D_*(s_0)z=B(z)z/2$。按[二次方程的分量](annulus.md#初始零点孤立)，第二式给 $y=O(x^2)$，第一式给 $a=0$。若三次式的混合系数 $b\ne0$ 就不能有非零小解，故 $b=0$。此时第二式为 $\lambda y=cxy+dy^2/2$，在小邻域必有 $y=0$。因此核方向局部固定，且 $B(e_0)e_0=0$。由严格单调和单位速率，$X_*$ 在这里为一条定向直线，速度为 $\pm e_0$。由重叠与连通，全段共用同一有向单位速度 $e$，得到 (3)。

末行的矩阵在同一条法线上乘实数，因为 $D_0,B(e)$ 都对称且消去 $e$。该数不穿零，而由 (1) 其斜率不为零。绝对值即所述严格单调一次函数。
