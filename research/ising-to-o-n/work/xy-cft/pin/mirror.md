# 给定真面后，一只小盒的整张白表与远处磁窗

**原格定理，研究推导待复核。** 取三维 $\beta_\chi$ 零场自由 XY，假设[非零全格距磁极限 W](../normalization.md)。给出一张坐标格面上的全部真角 $X$，在同一开半空间取相隔宏观距离的两组点。第一组 $A$ 在半径 $r$ 盒内，距真面至少 $cr$。读取 $A$ 的全部逐点高斯报告
$$
       Y_A=(\sqrt{\lambda_x}s_x+N_x)_{x\in A},
       \qquad 0\le\lambda_x\le T/X_r,
$$
$X_r$ 为普通二点盒和，$N_x$ 为独立标准二维高斯，$T$ 为任意固定正数。第二组 $B$ 在半径 $R$ 盒内，$d(A,B)\ge cD$，$D\ge\max(r,R)$。用 $a_r=\sqrt{X_r/r^3}$。记 $E_X$ 为给定真面后的条件期望，对任意 $v_j\ge0$ 支在 $B$，$\sum v_j\le C/a_R$，有
$$
 \boxed{\quad
 \left\|\sup_{G\in\mathcal L(v)}
           E_X\big|E[G\mid X,Y_A]-E_X G\big|\right\|_{L^2(X)}
               \le C_T\,\frac{a_D^2}{a_r a_R}.
       \quad}                                                       \tag{1}
$$
这里 $\mathcal L(v)$ 只要求[各点的弦长代价](window.md)至多 $v_j$。该测试可以在给定真面后选择；第一组可以看完整报告再决定一个任意有界读数。第二组距真面不要求正比例。第一组不需只用固定个数的线性磁窗，亦不需[任意秩报告](vector.md)的逐点算子范数包络。

式 (1) 还允许在右侧内外的条件期望中同时增加一份预先得到的报告 $U$。其支撑在同一开半空间，规格为固定有限个与 $A$ 同类的盒，大小可以不同，各盒只须距真面有自身半径的正比例。给定真自旋，全部报告的噪声相互独立。此时左端指
$$
     \left\|E_X\left[
        \sup_{G\in\mathcal L(v)}
          E\big[|E[G\mid X,U,Y_A]-E[G\mid X,U]|\mid X,U\big]\right]
                      \right\|_{L^2(X)} .                          \tag{2}
$$
常数还依赖盒数和共同的几何及强度常数。里面的测试可读 $U$。不先对 $U$ 取平方。

## 用两次后验共同换掉一个均值

先在反射对称的有限自由图上作。正负开半图之间没有直连边，反射为 $\vartheta$。给出 $X$ 后，两半独立同律。令 $P$ 为再给 $U$ 后的正半图后验，$p$ 为 $U$ 相对纯噪声 $\gamma_U$ 的条件密度。任意一份报告组 $C$ 的同位镜像作用写成
$$
                O_C=\sum_{x\in C}\lambda_x s_x\cdot s_{\vartheta x}
$$
多个报告允许同点相加，$O_U$ 记已有报告对应的作用。将两份 $P$ 分别放在正负半图上，置
$$
       Z=(P\otimes P)e^{O_A},\qquad
                \pi=Z^{-1} e^{O_A}(P\otimes P).
$$
$\pi$ 是两半图加铁磁镜像边、给同一向量实场的 XY 图。只加 $A$ 的边，未加 $U$ 的边。

记 $L_y$ 为 $Y_A$ 给定正半图自旋时的标准高斯似然，相对纯噪声 $\gamma_A$。对任意实或 欧氏向量读数 $G$，先把中心换成 $m=\pi G$。则
$$
 \begin{aligned}
  W_P(G)&=E[|E[G\mid X,U,Y_A]-P G|\mid X,U]\\
       &=\int |P[(G-PG)L_y]|\,d\gamma_A(y)
            \le 2\int |P[(G-m)L_y]|\,d\gamma_A(y),\\
   W_P(G)^2&\le 4 Z\sum_\alpha
                         \operatorname{Cov}_\pi(G^\alpha,\vartheta G^\alpha).
 \end{aligned}                                                       \tag{3}
$$
换中心只付二，因为 $P L_y$ 积分为一，$|PG-m|$ 至多为右端换中心后的积分。最后用 Cauchy 及 $\int L_y(s)L_y(s')\,d\gamma_A(y)=e^{O_A(s,s')}$。关键是**先换中心**，这样平方后没有两半接通所引起的均值漂移。

对标量 $G\in\mathcal L(v)$，用[逐表弦长比较 (2)](window.md#一份实场表)，(3) 右侧至多
$$
             4Z\sum_{i,j\in B}v_i v_j K^\circ_{i,\vartheta j}(\pi).
$$
给定 $X$，按 $p\,d\gamma_U$ 平均 $W_P$ 时，把 $p$ 放进平方内。于是 (2) 的平方至多为
$$
         4\sum_{i,j}v_i v_j E\int p^2 Z
                       K^\circ_{i,\vartheta j}(\pi)\,d\gamma_U .
                                                                    \tag{4}
$$
只保留 $X$ 时 $p=1$。上确界可用去掉基点值后的可数一致稠密族。

## 第一和最后一条新增边

以 $g(i,j)=E[s_i^1s_j^1]$ 记原图单色二点。令
$$
     l_x=\sum_i v_i g(i,x),\qquad
     \mathcal B_A(v)=
       \sum_{x\in A}\lambda_x l_x^2+
       \sum_{x,y\in A}\lambda_x l_x g(x,y)\lambda_y l_y .
$$
假定 $M=E e^{2(O_A+O_U)}$ 有上界。则
$$
      \boxed{\quad
       \sum_{i,j}v_i v_j E\int p^2 Z K^\circ_{i,\vartheta j}(\pi)
                              \,d\gamma_U
                    \le C\sqrt M\,\mathcal B_A(v).
       \quad}                                                       \tag{5}
$$
各步只用原图和确定的报告强度，允许 $A$ 与 $U$ 有公共位置。与[整面两条开迹](../screen/fold.md)相比，这里只有**一条**从正侧走到负侧的开迹。

事实上，$\pi$ 的归一化分母由 $Z$ 消去，两份后验分母由 $p^2$ 消去。按[标记路的削弱配分](../../continuity/noisy-path.md#一条带削弱参数的路)抽出该路，令 $b_x,b_{\vartheta x}\in[0,1]$ 为两侧所余半径。一份 $U$ 在 $x$ 的报告积分后给
$$
   \exp\left\{\lambda_x b_x b_{\vartheta x}s_x\cdot s_{\vartheta x}
             -\frac{\lambda_x}{2}(2-b_x^2-b_{\vartheta x}^2)\right\}.
$$
舍掉非正项，再积分 $X$。给定 $X$ 前两个原半图因子正好来自同一张零场自由图。于是整条开迹由加上 $O_A+O_U$ 的零场图中的开迹上盖，再乘 $E e^{O_A+O_U}$。仍保留两项限制，路径不许碰真面，且不许走 $U$ 所添的边。后一批边只在余配分中出现。因此路径必走 $A$ 的新增边。

恰走一次时，在该边 $x\to\vartheta x$ 断开。走至少两次时，在第一次 $x\to\vartheta x$ 和末次 $y\to\vartheta y$ 同时断开，两步的方向相同，因为两半间只通过这些边往返。先抽两侧的外段。每个外段只走旧边，其总质量各至多为原图的 $g(i,x)$、$g(j,y)$，单次时 $y=x$。这是[首次新增边比较 (2)](../channel/overlap.md#第一次用新增边)的抽路证明。已抽的半径削弱只减小零场二点，未抽的标签也随之削弱；对只走旧边的一段，余配分比由加边前的比值上盖。重复经过同一边时按有序副本选择，消去对应的阶乘。若有中段，放开全部限制，按增边后的 $g_*(\vartheta x,y)$ 上盖。

因此单次部分至多为 $\sqrt M\sum_x\lambda_x l_x^2$。多次部分以 $F=\sum_x\lambda_x l_x s_x^1$ 计，至多为
$$
       E[e^{O_A+O_U} F\,\vartheta F]
           \le \sqrt M (E F^4)^{1/2}
           \le \sqrt{3M}\sum_{x,y}\lambda_x l_x g(x,y)\lambda_y l_y .
$$
末步是零场实色 Wick。这样得到 (5)，不需增强图仍满足原图二点幂。

## 取原格尺度

按[同场镜像指数矩](../channel/overlap.md#同场镜像)或[真半空间的增压](../winding/mirror.md#条件抽样只加一组镜像边)，每个盒的 $O_C$ 在固定正精度的全部固定正指数矩一致有界。用 Hölder 得所需 $M$。对距镜面远大于盒径的盒也可直接在[一般非负权 (1)](../channel/overlap.md#一般非负权)的证明中使用两个互离盒的并。具体也可沿法向将盒移近到距面为自身半径的固定倍数，因为每阶展开后是同一测试与其镜像的配对，按[整层正转移](../../ising-ii/plane.md)随分离距离不增。有限自由子图的矩由全格上盖。

原图二点正规变化给 $l_x\le C a_D^2/a_R$。在 $A$ 上，$\sum\lambda_x\le C/a_r^2$，$\sup_x\sum_y\lambda_y g(x,y)\le C$。于是
$$
            \mathcal B_A(v)\le C\,a_D^4/(a_R^2a_r^2).
$$
将 (5) 代回 (4) 即得 (1)–(2)。对全格用反射对称的自由盒耗尽。对有限支撑的有界读数，其真面预测的二阶矩是与镜像的配对，故按[真面预测的传递](../screen/fold.md#无限整面的读法)在二阶收敛。对固定格距的有限报告，似然在报告紧集上对角表连续、有统一正下界和上界，预测比值可作同样传递。在紧集外用有界读数和实际高斯尾截去。对有限组测试同时作，再对稠密列取递增最大即可。

若不预先给真面，亦有同样的 (1)–(2)，此时把两个半图改为两份独立完整图，$X$ 取平凡记录。相同的二点上盖适用，同位重叠的正指数矩由[磁张量的阶乘增益](../arm/moment.md#全阶与报告)对两份独立样本展开即得。这里允许 $U$ 为任意固定有限组自然精度报告。若同时给出真面与其余整侧真角，结论仍只依赖真面。
