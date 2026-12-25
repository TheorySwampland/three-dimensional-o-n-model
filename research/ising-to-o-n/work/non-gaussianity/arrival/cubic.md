# 对称内边时的三次根矩

**研究推导，待复核。** 在[同一份源桥上改变签名](signature.md)的三维最近邻、固定有限 $N\ge3$、周期磁化率端点、W 及可积二荷牛顿纪录上。沿用该页取极限的次序。这里用的是场强 $t$ 的抽样，未固定源端数。给定平面外坐标 $y$ 后，在每条原边上取正反各半的分配。源边分配仍用光滑实表 $m$，现在允许 $|m|\le1$。

## 三次型

对 $h$ 光滑实值，将[条件生成函数 (2)](divergence.md#只给散度)的一个因子写成 $R_n(sh)$，即正源系数乘 $1+sh$，负源系数乘 $1-sh$，再取同一张电荷表的系数比。置
$$
      q=Ph,\qquad d_h=2h q-q^2,\qquad
      \Omega_3(h)=\left.\frac1{2t^2}\partial_s^3\log R_n(sh)
                                                      \right|_{s=0}.
$$
对 $h\ge0$，$\Omega_3(h)=t^{-2}\sum_j\lambda_j^3$，其中 $\lambda_j$ 是 $R_n(sh)$ 的实根负倒数，与[端点对数 (3)](divergence.md#一个区域内的配对数)相同。对数展开的三次项绝对可和，亦可从实根多项式逼近取极限，因为平方和有界而趋于零的尾根对三次项没有贡献。实带号窗时只用导数定义。

对任意光滑实测试 $h,k$，三次型的对称极化满足
$$
 \boxed{\quad
        \mathbf E \Omega_3(h,h,k)\longrightarrow
              \tfrac12\int m\left[k q^2+d_h Pk\right]d\nu .
       \quad}                                                       \tag{1}
$$
特别 $k=h$ 得 $\frac12\int m(3h q^2-q^3)d\nu$。当 $m\equiv1$，第一份取全部正端，$R_n$ 来自齐次式。按删去一枚的位置读根分布时，(1) 给出平均二次矩的密度
$$
            \mathcal L_h=\tfrac12(q^2+P d_h)
                  =q^2+\frac1{4\pi p}G*(p|\nabla q|^2) .             \tag{2}
$$
具体定义见末节。第二项正好是删去位置给定后的剩余方差在平均中的贡献。

## 允许源边只用一侧

先说明[共同签名公式 (1)](signature.md#结论)对任意 $|m|\le1$ 仍成立。保持所有内边双向正，允许不对称。记 $m_s=sm,\ a_i=(1+m_s(i/R))/2$，$0\le s<1$。固定与 $s$ 无关的原始读数
$$
      F_h=A_h+(T_{mh}-t a_{mh}),\qquad
      a_l=\int l\,d\nu,\qquad X(n)=\mathcal U_{m_s}F_h .
$$
要点是 $F_h$ 中的 $m$ 始终为目标的表。$X(n)-B_h(m_s)$ 与只读 $y$ 的 $\widehat T_{mh}-t a_{mh}$ 在二阶范数相差 $O(1/t)$，由[纵向预测 (2)](dynamics.md#条件极限)及收缩。下文将[共同签名](signature.md#扣去显式的源端项)中的 $B_h$ 换成 $X$ 作单步比较，最后再去掉同一份 $y$ 的读数。

写
$$
         D_X=X^2-\mathcal U_{m_s}(F_h^2).
$$
有一致于 $0\le s<1$ 的估计
$$
       \limsup_R\sup_s\mathbf E|D_X-G_{hh}|^2
                                                 \le C_h/t^2 .       \tag{3}
$$
为证先取 $h\ge0$。看 $F(z)=\mathcal U_{m_s}\exp(zF_h)$，除实指数外均沿正源增加、负源减少，故有[实稳定逼近](coherent.md#二阶核与无零点)。有限逼近的根负倒数 $\beta_j$ 满足 $|\beta_j|\le 2\|h\|_\infty/t$，因为
$$
            \frac{1\pm m_i}{1\pm s m_i}\le2 .
$$
因此 $F(z)F(-z)$ 的二次项是 $-D_X$，四次项是 $(D_X^2-Q_X)/2$，其中 $0\le Q_X\le4\|h\|_\infty^2 D_X/t^2$。这从有限逼近的 $\sum\beta_j^2,\sum\beta_j^4$ 直接传递。平均后的乘积由 Parseval **精确等于** $\langle e^{2z A_h}\rangle_t$，与 $s$ 无关。按固定 $t$ 的磁场极限比较前两项得 (3)。这些系数在有限图可逐项取期望，因为 $F$ 的各阶系数有二阶范数，$D_X\ge0$，且 $D_X^2=2[z^4]F(z)F(-z)+Q_X$。对一般带号 $h$，用非负测试的二次极化即可。

按[单步均方 (4)](dynamics.md#取像及单步)，将 $A_h,B_h$ 换为 $F_h,X$。一阶式因 $\bar F_h-F_h=-2 A_h$ 不变。二阶式仍能减去 $y$ 的读数，并按 (3) 把 $D_X$ 换为 $G_{hh}$。最后的配对中
$$
      |F_h|^2-\bar F_h^2=-2 A_h^2+2 A_h(T_{mh}-t a_{mh})
$$
的第二项与 $Q_{v,\epsilon}$ 的期望为零，因为虚轴反射。故[条件计数估计 (5)](signature.md#固定偏置的条件计数)对 $X$ 的单步差仍成立，误差一致于 $0\le s<1$。这里固定 $R,t$ 后取 $s$ 的上确界也适用。确实所有原始自旋均值与 $s$ 无关，涉及取像的误差在该页的二阶范数界中有统一上界。

用 $X$ 代入[沿线微分 (6)](signature.md#扣去显式的源端项)。对平方中的权，按该页 (4) 需要控制
$$
    \mathbf E\sum_i
      \left(\frac{\dot a_i^2}{a_i^2}\bar N_i^+
                                     \mathfrak e_i(n-e_i)^2
       +\frac{\dot a_i^2}{(1-a_i)^2}\bar N_i^-\mathfrak e_i(n)^2\right),
$$
其中 $\mathfrak e_i$ 是 $X$ 的单步误差。由该页 (3)，乘回 $C_n^2$ 并在首项移表，两项分别带 $\dot a_i^2/a_i$ 和 $\dot a_i^2/(1-a_i)$。所以所需二阶范数至多为一致趋零的数乘 $(1-s)^{-1/2}$，在整条线段可积。独立签名的条件方差那一步不付此因子。

固定有限图上先送 $s\uparrow1$，在共同源端样本上 $n(m_s)$ 几乎处处最终等于 $n(m)$，且极限表的分母严格正，故取像在该样本上连续。用 Fatou 保留上述一致二阶上界，或者先对任意 $s<1$ 比较 $X(n(m_s))$ 与起点的条件平均，再在这个差上用 Fatou。最后去掉两端相同的 $\widehat T_{mh}-t a_{mh}$，得
$$
           B_h(m)=Z_h^*+K(mPh)+\xi_m(Ph)+o_{L^2}(1)
$$
对所需的闭区间也成立。

## 二阶系数同一次项的配对

用 $\mathcal B_h$ 表[一份真实源桥的端点乘积和](divergence.md#与真实振幅的条件投影)，用
$$
     D_h=\frac{\mathbf E[\mathcal B_h\mid y,n]}{t^2},\qquad
     L_k=B_k(m)+\mathcal U_m(T_{mk}-t a_{mk})
$$
分别表负的对数二阶导数及中心一阶导数的定标。确实在 $R_n$ 中还原指数，方向 $k$ 的原始插入为 $t(A_k+T_{mk})$。考虑
$$
            \mathbf E\left[e^{-2v t^2 a_{mk}}
                            R_n(vk+zh)R_n(vk-zh)\right]
                   =\big\langle
                 e^{2tv(T_{mk}-t a_{mk})+2tz A_h}\big\rangle_t .
$$
等式按 Parseval 对实参数得到。若 $m$ 达到端点，变化只乘原来已有的源，未激活任何新项，故原来为零的系数仍为零。

左边 $vz^2$ 系数为
$$
          2t^2\mathbf E\,[\Omega_3(h,h,k)-tD_h L_k] .
$$
右边在固定 $t$ 送格距后该系数为零，因中心高斯奇矩为零。$\mathbf E L_k\to0$。可逐系数积分，因二次对数导数用 $\mathcal B_h$ 的条件均值，$\mathcal B_h$ 有各固定阶矩，另有原始取像导数的二阶矩。于是 (1) 的左侧可换成
$$
     \mathbf E\,\frac{\mathcal B_h-t^2G_{hh}}{t}
                         \left(B_k(m)+\widehat T_{mk}-t a_{mk}\right)
                                                         +o(1).     \tag{4}
$$
这里用过纵向预测。误差的另一因子有统一二阶上界，因为
$\lim_R\operatorname{Var}\mathcal B_h=t^2G_{h^2,h^2}$
由[端点乘积的方差](divergence.md#与真实振幅的条件投影)得到。

由[条件横向响应 (2)](../rotation/projection.md#两个非负误差)，对任意实光滑测试 $l$ 有
$$
    \mathbf E\,\frac{\mathcal B_h-t^2G_{hh}}{t}
                       (\widehat T_l-t a_l)
                                   \longrightarrow \tfrac12\int l q^2\,d\nu .
                                                                    \tag{5}
$$
所引页的横轴与纵轴均比这里大 $\sqrt2$ 倍，场强也换成 $\sqrt2 t$。因此在该页的 $\widehat{Y_{fh}^2}$ 与这里的 $\mathbf E[\mathcal B_h\mid y]/t^2$ 完全相同的情况下，两个定标各去掉一个 $\sqrt2$，正是 (5) 的系数。这一步不需要 $q$ 本身紧支。

对源边计数，把物理源窗换成 $f e^{s l}$，在 $s=0$ 微分 $\mathbf E\mathcal B_h$，得
$$
       \lim_R\operatorname{Cov}(\mathcal B_h,N(l))
             =\left.\partial_s\right|_0
                    t^2G(f e^{s l}h,f e^{s l}h)
             =2t^2\int l h q\,d\nu .
$$
这里 $t$ 固定，先在有限图对[单份端点乘积式](../rotation/edge.md#端点对的条件生成式)和配分求导，再按磁场 Wick 取极限即可。减去 $\widehat N(l)=2t\widehat T_l$ 的贡献，按 (5) 有
$$
         \mathbf E\,\frac{\mathcal B_h-t^2G_{hh}}t K(l)
                                  \longrightarrow\tfrac12\int l d_h\,d\nu .
                                                                    \tag{6}
$$

最后将共同签名公式代入 (4)。$\xi_m$ 与原始桥条件正交。内部签名对称时，$Z_k^*$ 对给定 $y,k_{\rm edge}$ 的平均也为零，其中 $k_{\rm edge}$ 表无向边数。事实上把所有内部签名反向，再反向公平的源边签名，$n(0)$ 变成 $-n(0)$；对称分配时 $B_k(0)$ 随之变号。内部签名不读取真实方向和接合，故这项与 $\mathcal B_h$ 的乘积均值为零。(5)、(6) 分别取 $l=mk,mPk$ 就是 (1)。若内边不对称，右边要再加
$$
          \mathbf E\,\frac{\mathcal B_h-t^2G_{hh}}{t} Z_k^* ,
$$
仅此项的极限尚未识别，它不随 $m$ 改变。

## 单侧删除的含义

取 $m\equiv1$，用 $M$ 表总电荷，恰为源桥条数。给定 $M>0$ 和电荷表，正端多项式为 $M$ 次齐次式。以 $\mu_i$ 表[删去磁端处](resolvent.md#在删去的磁端处取根)的条件位置分布，$\pi_i$ 为该处关于 $h$ 的根概率；$h$ 可带号。由所引页 (2)，
$$
    \Omega_3(h,h,k)=
       \frac M{t^2}\sum_i\mu_i k(i/R)\int\lambda^2\,d\pi_i .
$$
$M=0$ 时此项取零。固定 $t$ 送格距后 $M$ 服从均值 $t^2$ 的 Poisson 分布，根模至多 $\|h\|_\infty$。因此先格距后大场，因子 $M/t^2$ 可撤去。由 (1) 和 $P$ 的自伴性，所示二次矩对位置的极限密度为 $(q^2+P d_h)/2$。由[删去一枚时的逐根式](deletion.md#结论)或该页的单侧实源证明，根的条件一次矩在按 $\mu_i$ 抽到的位置均方逼近 $q$。此处可把该页的平面外权去掉，因为其单侧实源证明只用物理磁矩及横向替代。故条件方差的平均密度为 $\mathcal L_h-q^2$。

在牛顿核上，[乘积法则 (2)](../rotation/energy.md#磁线性投影的记法)为
$$
         L(pq^2)=f d_h-\frac{p}{2\pi}|\nabla q|^2 .
$$
两个势在无穷远都衰减，取逆得到 (2)。

## 固定任意整数条桥

在 $m\equiv1$ 的情况下，(2) 的密度识别还可以把 $M$ 固定为每个指定的正整数。确切地说，令 $\mathbb E_j$ 表给定 $M=j$ 的期望，没有平面外增边，则
$$
      \lim_{j\to\infty}\limsup_R
      \left|
          \mathbb E_j\sum_i \mu_i k(i/R)\int\lambda^2\,d\pi_i
                   -\int k\mathcal L_h\,d\nu\right|=0 .            \tag{7}
$$
记绝对值内的带号差为 $c_{R,j}$。有
$$
          \limsup_R |c_{R,j}-c_{R,j-1}|\le C/\sqrt j\qquad(j\ge2).
$$
确实按 $\mu_i$ 删去一枚后的分布与原来给定 $M=j-1$ 的分布只差 $O(1/\sqrt j)$ 于总变差，见[去掉磁端数的随机化](deletion.md#去掉磁端数的随机化)，此处[边缘方差 (5)](coupling.md#高斯反设的后果)同样可去掉平面外权。删去前后的根交错，模至多 $\|h\|_\infty$，故按次数归一的三次根矩在逐表比较时仅差 $O(1/j)$。对 $k,h,h$ 用三次极化即可。所有 $c_{R,j}$ 一致有界。

若 (7) 失败，取一列 $J\to\infty$，为每个 $J$ 选格距子列使全部 $j$ 的 $c_{R,j}$ 同时趋于 $c_j^{(J)}$，且 $|c_J^{(J)}|$ 有一致正下界。由相邻阶估计，在格点 $(j-J)/\sqrt J$ 上取值 $c_j^{(J)}$ 并线性插值，沿子列在每个固定紧集上一致收敛到一个有界连续函数 $c$。对任意固定实数 $r$，在该 $J$ 的子列中取 $t^2=J+r\sqrt J$。原来的 Poisson 平均结论和 Poisson 中心极限定理给
$$
             \int c(x)e^{-(x-r)^2/2}\,dx=0 .
$$
这里先撤去 $M/t^2$，$M=0$ 的定义无关极限。固定 $J$ 时各阶的概率趋于 Poisson 质量，故有界读数可以先截断求和。再送 $J\to\infty$ 时格距子列允许变化，因为前文结论用的是格距上极限。于是有限带号测度 $c(x)e^{-x^2/2}dx$ 的双侧 Laplace 变换恒为零。按整函数延拓和 Fourier 唯一性得 $c=0$，与 $|c(0)|>0$ 矛盾。此处被平均的量有符号，单用一个中心处的 Poisson 质量下界是不够的。
