# Q1　磁化率倒数的跨温度比较

取 $N=3,4$，用[倾斜投影](tilt.md)的 $K,b,T,Q,H,S,c_N$。三维偶环面每条边耦合 $\beta$，纵场为无量纲的 $hX$，$M=M_n(\beta,h)=\langle X_0\rangle$，$b=b_{0,e_1}$。写 $\chi_n,\chi$ 为有限环面和周期极限的零场点积二点函数之和，$1/\infty=0$。

## 一　均匀场

在任意有限图的非负同轴场下，固定键 $ij$，在 $S$ 上加观察点下标 $a$，有
$$
                  \sum_a h_a S_a=2 b_{ij}.                         \tag{1}
$$
让全局旋转生成元 $DX=-Y,\ DY=X$ 分别作用于 $Y_iX_j$ 和 $X_iY_j$ 乘 Gibbs 权，边权不变，两次积分为零，相加即得。又 $0\le b_{ij}\le m_i m_j$，用[同号矩](slot.md)式 (3)，也可用 $S_a\le K_{ai}m_j+K_{aj}m_i$ 与 $\sum_a h_a K_{ai}=m_i$。

回到均匀正场。由平移和立方对称，
$$
      \partial_\beta M=3\sum_a T_a,\quad
      \partial_h b=\sum_a H_a,\quad
      2 b/h=\sum_a S_a .
$$
由[逐键式 (1)–(2)](tilt.md)，$\partial_h b\ge0$。令 $A=\min\{\partial_h b,2b/h\}$，则
$$
 -3c_N A\le\partial_\beta M\le 3A,\qquad
 \boxed{\quad
 -6\,\frac b{M^2}\ \le\
 \partial_\beta\frac hM\ \le\ 3(N-2)\frac b{M^2}.
 \quad}                                                           \tag{2}
$$

## 二　倒数界

对于 $0<\alpha<\theta$，$\Delta=\theta-\alpha$，
$$
 \boxed{\qquad
 -\frac6N\Delta
 \ \le\ \frac1{\chi(\theta)}-\frac1{\chi(\alpha)}
 \ \le\ \frac{3(N-2)}N\Delta .
 \qquad}                                                         \tag{3}
$$
有限周期图的 $\chi_n$ 同样成立。确实 (2) 中 $b/M^2\le1$，先积分，再用有限体积零场对称性 $M_n/h\to\chi_n/N$。若极限二点不可和，非负性及局部收敛给 $\chi_n\to\infty$。若可和，用[磁化率判据](susceptibility.md)式 (2) 的一致指数尾，故也有 $\chi_n\to\chi$。这证明 (3)，并由等度 Lipschitz 性得 $\chi_n^{-1}$ 在每个正紧温区上一致收敛。

记 $p_n,p$ 为有限和极限每点压强。若 $m_\alpha=m_*(\alpha)>0$，对每个 $h>0$，
$$
 \boxed{\quad
   \partial_h^- p(\theta,h)\ge
          \frac{h}{h/m_\alpha+3(N-2)\Delta}.
 \quad}                                                           \tag{4}
$$
在任意 $0<t<h$，由 (2) 积分及有限图凸性，
$$
 \frac{p_n(\theta,h)-p_n(\theta,t)}{h-t}
 \ge M_n(\theta,t)\ge
      \frac{t}{t/M_n(\alpha,t)+3(N-2)\Delta}.
$$
由原温度从零到 $t$ 的割线，$\liminf_n M_n(\alpha,t)\ge m_\alpha$。先令 $n\to\infty$ 再令 $t\uparrow h$ 即得，不要求正场极限可微。

故若出现有序分支的有限右端 $r$，则 $\chi(r)=\infty$，且
$$
        \chi(\theta)\ge\frac{N}{3(N-2)(\theta-r)}
                \quad(\theta>r).
$$
若 $\chi(\theta)=\infty$，该约束自动成立。(4) 对固定温差在 $h\downarrow0$ 时仍退化。

## 三　端点自由的标记链

设 $X_\Sigma=\sum_x X_x,\ Y_\Sigma=\sum_x Y_x$，在零场有限图上引入
$$
 R_n=\langle Y_0 X_{e_1}Y_\Sigma X_\Sigma\rangle,\qquad
 \omega_n=\frac{R_n}{(\chi_n/N)^2}\in[0,1].
$$
由 (1) 的第一项旋转计算，$b=h\langle Y_0 X_{e_1}Y_\Sigma\rangle_h$，从而 $b/h^2\to R_n$。由 $0\le b\le M^2$ 即知 $\omega_n$ 的范围。(3) 的有限图两端常数均可再乘 $\Delta^{-1}\int_\alpha^\theta\omega_n(\beta)\,d\beta$。

用零场配对图加两枚有序的 $X$ 标签，两端在全图独立求和，再整体归一化，记两枚标签间的链长为 $\ell$，图律为 $\mathbb D_n$。允许两端相同，零长也计。则
$$
          \mathbb E_{\mathbb D_n}\ell=
                  6\beta\,\frac{R_n}{\chi_n/N}
                  =\frac{6\beta\chi_n}{N}\omega_n .                \tag{5}
$$
分母为 $\langle X_\Sigma^2\rangle=|\Lambda_n|\chi_n/N$。任取一条链上副本，切开后把第一枚标签与同侧切口都改为 $Y$，另一侧仍为 $X$。于是每条无向边给出两种定向的 $\beta R_n$，其余权重和副本阶乘如[单链切边](tilt.md#三标记链的逐键恒等式)。这就给出 (5)。

令 $K_{\rm tot}$ 为总边副本数，$\mathbb P_n$ 为普通零场图，写
$$
 d_n=
 \frac{\mathbb E_{\mathbb P_n}K_{\rm tot}-\mathbb E_{\mathbb D_n}(K_{\rm tot}-\ell)}
      {\mathbb E_{\mathbb D_n}\ell}.
$$
正逆温时分母严格正。对 $\chi_n$ 的配分比直接求导并用 (5)，得到
$$
     \partial_\beta\frac1{\chi_n}=\frac6N\,\omega_n(d_n-1),
       \qquad 0\le d_n\le N/2 .                                    \tag{6}
$$
最后一个范围由 (2) 取零场极限即得，有限图用 Taylor 展开可连同 $\beta$ 导数一起取极限。

若从有序 $\alpha$ 走到可和的 $\theta$，则
$$
        \lim_n\int_\alpha^\theta \omega_n(d_n-1)\,d\beta
                    =\frac N{6\chi(\theta)}>0 .
$$
在 $\chi=\infty$ 的整个区间上无此正下界，但把 (6) 乘 $\chi_n$ 再积分可直接控制 $\log\chi_n$。由[周期盒磁化](loop.md)式 (4)，若 $m_*(\alpha)>0=m_*(\theta)$，不论目标是否可和，都必须有
$$
       \lim_n\int_\alpha^\theta
               \mathbb E_{\mathbb D_n}\ell\,(d_n-1)\,
                         \frac{d\beta}{\beta}=+\infty .              \tag{7}
$$
这里 $\chi_n/|\Lambda_n|\to m_*^2$，故积分恰为 $\log(\chi_n(\alpha)/\chi_n(\theta))$。式 (5)–(7) 的恒等式本身对任意 $N\ge3$ 成立，$\omega_n\le1$ 也可用[同号矩](slot.md)直接得到。三、四分量才在这里有 $d_n$ 的上下界。需要控制的是相对于一的超额，尚未排除它在长链加权后产生发散积分。
