# 用一次矩读有限窗首根和体根数

研究推导，待复核。采用[实窗误差](box.md)的三维最近邻单位球面模型，任意固定 $N\ge2$。设
$$
      I_\alpha(h)=\int_0^h (h/t)^\alpha J(t)\,\frac{dt}t,
          \qquad 0<\alpha<1/2.
$$
这里 $P(h)$ 是齐次实场体增压，$J(t)=t^2\sum |x_1|T_t(x)/2$ 为真实横核读数。记 $\sigma_L,\sigma$ 为[有限窗与齐次体](../response/count.md)的每体积 Lee–Yang 正根测度，$r_{1,L}$ 是无场周期极限中只在 $B_L=[1,L]^3$ 加场时的首正虚根模长。令 $p_{B_L}$ 为该窗的每点增压。各常数可依赖 $\alpha$。

## 结论

对 $z\in\mathbb C\setminus(-\infty,0]$，有
$$
  \boxed{\quad
      |P(\sqrt z h)-p_{B_L}(\sqrt z h)|
          \le \frac{C_\alpha I_\alpha(h)}L
              \frac{\max(|z|,|z|^{-1})}{\cos^4(\arg(z)/2)} .
        \quad}                                                      \tag{1}
$$
因此在正轴上误差的每一阶对数导数亦至多为 $C_{k,\alpha} I_\alpha(h)/L$。对 $0<\epsilon\le1/2$，还有
$$
 \boxed{\begin{aligned}
     \sigma_L([0,h])&\le\sigma([0,(1+\epsilon)h])
                            + C_\alpha\epsilon^{-4} I_\alpha(h)/L ,\\
     \sigma([0,h])&\le\sigma_L([0,(1+\epsilon)h])
                            + C_\alpha\epsilon^{-4} I_\alpha(h)/L ,\\
     L^2 I_\alpha(h)\le c_\alpha,\quad 0<h\le c_\alpha
                &\ \Longrightarrow\quad r_{1,L}>h ,\\
     \sigma([0,h])&\le C_\alpha I_\alpha(h)^{3/2}
                             \qquad(0<h\le c_\alpha).
 \end{aligned}}                                                     \tag{2}
$$
与[用互补单荷的结果](../response/count.md#结论)相比，这里只用实相位的一次矩，平滑宽度 $\epsilon$ 的损失多两次幂。不是对任意子窗场表的估计。无需对 $\beta$ 加发散或磁化条件。

## 先看一刀

沿用[镜像平分](box.md#不同场强时先反射再铺满)的 $R_k(L),f,g,F(r,s),B(r,s)$。对局部非负场表 $u$ 以 $a_j(u)$ 记 $\pi e^{\mathrm i a X_u}$ 的正根。对 $q\in C^4([0,1])$、$q(0)=0$，写
$$
        S_q(u)=\sum_j q((1+a_j(u)^2)^{-1}).
$$
根按重数求和。因 $\pi e^{z X_u}$ 是偶整函数、指数型且仅在虚轴有零点，根乘积给出 $\sum_j a_j^{-2}<\infty$。每一刀有
$$
 \begin{aligned}
   |S_q(h(f+g))-S_q(h f)-S_q(h g)|
       &\le C\|q\|_{C^4}
               \int_0^h\frac{dr}r\int_0^r B(r,s)\frac{ds}s\\
       &\le C_\alpha\|q\|_{C^4} L^2 I_\alpha(h).
 \end{aligned}                                                       \tag{3}
$$
后一行用[对所有盒同时吸收](box.md#对所有盒同时吸收)中的 $U$，并用 $r^\alpha\le h^\alpha$。

证明前一行时先取 $q_z(x)=\log(1+zx/(1-x))$，$\Re z>0$。虽在 $x=1$ 不光滑，其根和正是按 $\sqrt z$ 缩放真实场所得的对数配分。等分差写成 $\int_0^h\int_0^h z F_{12}(\sqrt z r,\sqrt z s)\,dr\,ds$。对每组 $r,s>0$ 取[横纵轴联合谱 (2)](../../../ising-to-o-n/work/infrared/sharpness/ray-spectrum.md#结论)中的 $u=r f+s g,\ v=r f$，因两支撑不交，直接得到
$$
 \begin{aligned}
      z r s F_{12}(\sqrt z r,\sqrt z s)
         &=2\int\frac z{(b+z)^2}\,d\mu(b)
                        -24\int\frac{z^2}{(b+z)^4}\,d\nu(b),\\
      B(r,s)&=2\int\frac{d\mu(b)}{(b+1)^2},
                              \qquad 0\le d\nu(b)\le b\,d\mu(b).
 \end{aligned}                                                       \tag{4}
$$
可以先在有限偶周期盒证明以下估计，再取局部极限。此时 (4) 用原有限图形式，$z$ 的割面延拓由沿共同射线的 Lee–Yang 定理保证。对任意 $z$ 在此割面，$|b+z|\ge\cos(\arg(z)/2)(b+|z|)$，故第一行模至多
$$
        C \frac{\max(|z|,|z|^{-1})}{\cos^4(\arg(z)/2)} B(r,s).
$$
两次积分后按对称性取两倍三角区域，得到 (1) 所需的单刀估计。

为证 (3)，令 $w(b)=q((1+b)^{-1})$，$Y=b w'(b)$。当 $q=q_z$ 时 $Y=-z/(b+z)$，故 (4) 右侧第一行可写成
$$
                2\int Y'\,d\mu
                    +\int(12Y''+4bY''')\,d\nu .
$$
该表达式对 $q$ 线性。取 $z=1$ 的任意正阶导数，得到非零常数倍的 $q(x)=x^j$，$j\ge1$。因此对 $q(0)=0$ 的任何多项式，等分差就是此线性表达式按 $dr/r\,ds/s$ 在整个正方形上积分。也可逐点先取任意阶导数，所需支配用 (4) 在 $z=1$ 附近的复界，故与测度的选取无关。

直接求导给
$$
           |Y'(b)|+b|Y''(b)|+b^2|Y'''(b)|
                   \le C (1+b)^{-2}\|q\|_{C^4}.
$$
与 (4) 第二行合用即可上估线性表达式。根和在 $C^1$ 范数下连续，四次导数作多项式逼近并逐次积分即可推广至 $C^4$。送有限盒至 $\pi$ 时，三角区域可由 $B(r,s)\le r s\, |R|^2$ 支配。有限窗的缩放配分及其各阶导数局部一致收敛，根和先对多项式按 $z=1$ 处导数读出，再按上面的一次导数界逼近。故 (3) 成立。

## 合并窗口

从 $B_L$ 到 $B_{2L}$ 依次镜像倍增三次，从 (3) 或 (4) 的复界得到每体积误差 $O( I_\alpha(h)/L)$，分别乘所列的函数因子。逐次倍增求和，实轴极限是体压强，复极限由割面内的正规性确定。对根和取极限时，单体积测度均满足 $\sigma_L([0,a])\le a$，由场导数上界一和根乘积即可。因此在 $(1+(a/h)^2)^{-1}$ 的测试下由局部弱收敛可取极限，无穷端一致可积。得到
$$
       \left|\int q((1+(a/h)^2)^{-1})\,d(\sigma_L-\sigma)(a)\right|
                     \le C_\alpha\|q\|_{C^4} I_\alpha(h)/L .
$$
取 $[1/2,1]$ 上为一、在 $[0,1/(1+(1+\epsilon)^2)]$ 上为零、全程介于零一间的光滑截断，范数 $O(\epsilon^{-4})$，得 (2) 前两行。

为处理一般整数边长的首根，先把窗口扩大到下一个二次幂，使用下节的首根单调性。对 $2^j$ 边长，在第 $k$ 次分割时三刀合计，取 $\epsilon_k=c_0\,2^{-k/4}$，容许根半径 $h_k=h\prod_{i<k}(1+\epsilon_i)\le2h$，其中 $c_0$ 足够小。由[两组场比较 (2)](../pressure/phase.md#结论)得 $J(2t)\le4J(t)$，相同放大界适用于 $I_\alpha$，且 $I_\alpha$ 不减。因此该层未除体积的总截断误差至多
$$
       C_\alpha \epsilon_k^{-4}(L2^{-k})^2 I_\alpha(2h)
                      \le C'_\alpha 2^{-k} L^2 I_\alpha(h).
$$
若最初至少有一枚半径不超过 $h$ 的根且 $L^2 I_\alpha(h)$ 充分小，则每一代至少有一子盒有半径不超过 $h_{k+1}$ 的根。到单点与 $2h<1$ 矛盾，因为其特征函数实部严格正。因此 (2) 第三行成立。最后取 $L$ 为充分小常数乘 $I_\alpha(h)^{-1/2}$ 的整数部分，使 $r_{1,L}>2h$，用 (2) 第二行，若该尺度有界就用 $\sigma([0,h])\le h$，得到末行。

## 窗口扩大时的首根

若 $0\le u\le v$，则 $a_1(v)\le a_1(u)$。确实，把平面正负两类源都取 $u/2$ 后，仅将第一表乘 $z$，所得配分关于 $z$ 的根为 $-a_j(u)^2$。在有限图的[实稳定多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)中，固定第二表，第一表从 $z u/2$ 到 $z v/2$ 对应沿半正定方向增大二元行列式的矩阵，见[单表比较](../response/thinning.md#单表比较)。故每个正倒根均不减，再对第二表用同一论证。极限用 Hurwitz，容许没有根时首根取无穷。最后取无场偶周期极限并再次用 Hurwitz。
