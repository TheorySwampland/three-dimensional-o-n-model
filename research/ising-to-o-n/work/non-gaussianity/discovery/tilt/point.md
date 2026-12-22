# 三维消矩平均的权范数

**研究推导，待复核。** 在[单点预测](../../../large-charge/pointprediction.md)所取的三维零场临界全格态，任意固定 $N\ge2$，$q_x$ 为固定无迹二次型，令 $\mathcal P=\sigma(s_x:x_1\le0)$。则对 $l\ge1,\ p\ge2$，
$$
          \boxed{\quad
            \|\mathbb E[q_{le_1}\mid\mathcal P]\|_p
                      \le C\,p^2/l .
             \quad}                                                  \tag{1}
$$
这里将原文的 $p^{5/2}$ 改为 $p^2$。不用任何二荷增长条件。关键是按消矩权的实际宽度在普通二点平方上切开求和。

## 每一份平均

用该文[三个方向的权](../../../large-charge/pointprediction.md#一个消矩平均) $\Omega_h$，中心 $le_1$，参数 $d$，$h\ge2d$。写 $m=\lfloor h/d\rfloor$。每一方向的 $m$ 组插值节点各按 $1/m$ 取平均，节点 $jm+t$ 的系数模至多 $C/[m(1+|j|)]$。三方向构成整基，故
$$
         \|\Omega_h\|_2\le C m^{-3/2},\qquad
         \|\Omega_h\|_{4/3}\le C m^{-3/4}.
$$
记 $W(x)=(1+|x|_\infty)^{-2}$，$V=|\Omega_h|$。有
$$
 \begin{aligned}
     \langle V,W*V\rangle
      &\le\|V\|_2^2\|W\mathbf1_{|x|\le m}\|_1+
                \|V\|_{4/3}^2\|W\mathbf1_{|x|>m}\|_2\\
      &\le C(m^{-3}m+m^{-3/2}m^{-1/2})\le C m^{-2}.
 \end{aligned}
$$
第一步是 Young 和 Hölder。由[临界轴值上界](../../../continuity/endpoint.md#定理)，普通二点平方受 $CW$ 控制。因而用[无迹二次场的指数矩 (1)](../../../large-charge/tensorpressure.md)并在条件期望上用 Jensen，得到
$$
   T_h=\mathbb E\left[\sum_x\Omega_h(x)q_x\mid\mathcal P\right],
       \qquad \|T_h\|_p\le Cp d/h .
$$
$h<2d$ 时直接取中心点，调整常数即可。

## 从平均到中心

取 $d=\lceil4p\rceil$。记 $U=\mathbb E[q_{le_1}\mid\mathcal P]$。由[反射消矩 (7)](../../../large-charge/pointprediction.md#用面对角反射控制误差)，
$$
             \|T_h-U\|_2\le C (C_* h/l)^d/l
$$
于 $h\le c_* l$，因每一对镜像的无迹二次矩至多 $C/l^2$。取 $h_0$ 为不超过 $c_*l$ 的最大二次幂，缩小 $c_*$ 使 $C_* c_*<1/2$。若 $h_0<2d$，则 $l\lesssim p$ 直接成立。否则在 $h\le h_0$ 的二进档上，插值二阶和 $2p$ 阶得
$$
     \|T_h-T_{h/2}\|_p\le
        C l^{-1} (C_*h/l)^{d/(p-1)}
                    (p d l/h)^{1-1/(p-1)}
       \le C p^2 (h/l)^2/l .
$$
求和并加上 $T_{h_0}$ 即得 (1)。
