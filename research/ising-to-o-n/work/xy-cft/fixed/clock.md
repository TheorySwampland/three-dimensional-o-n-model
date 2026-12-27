# 由保球不变事件读出对数尺度

**研究推导，待复核。** 取[三次底荷的非零热调和余量](../pairball/affine.md#结论)，假定其正底矩有限并归一为一。沿用[不变事件的密度](../pulse/orbit.md#结论)及[同心热步的精确搬动 (5)–(6)](../pulse/orbit.md#一次远距离热步怎样搬动全群平均)。本文的尺度读数只由球面角记录的保球不变事件读出。未证明这样的余量存在。

## 结论

记 $\mathsf G=SO_0(3,1)$，不变事件域为 $\mathcal I$，$\sigma=(u\,d\rho)|_{\mathcal I}$，$d\mu=u^2d\rho$，$u=v/W$。以 $m(t)=m_{e^t}$ 表 $p_{e^t}\,d\rho$ 在 $\mathcal I$ 上相对 $\sigma$ 的密度。有一个 $\mathcal I$ 可测的正整数值函数 $\tau$，使
$$
          \boxed{\qquad
          \lim_{M\to\infty}\sup_{t\ge0}
                \int_{\{|\tau-t|>M\}}m(t)\,d\sigma=0 .
                 \qquad}                                            \tag{1}
$$
故给定 $t\ge0$，只需一次观察便可在固定的乘法误差内以任意预给高概率定位 $e^t$。容许误差仅依赖所求概率和原调和权。特别在相隔趋于无穷的任意两个非负对数尺度，两个不变事件律的总变差距离都趋一。末节将[低频谱障碍](frequency.md)中的频率列换为一整段。

先把 $h$ 换成
$$
           \widetilde h=\int_{\mathbb R}h_{e^b}
                               \frac{\epsilon}{2}e^{-\epsilon |b|}\,db,
                       \qquad \epsilon=1/8 .
$$
这仍有全部调和性质。以下至撤销平均之前均用此权，省略波浪号。于是 $p_{e^a}$ 和 $m(a)$ 作为非负函数分别满足
$$
            p_{e^{a+b}}\le e^{\epsilon|b|}p_{e^a},\qquad
            m(a+b)\le e^{\epsilon|b|}m(a).                          \tag{2}
$$
本页只需每对参数的几乎处处序，不要求共同零集。

## 热步和保球群的局部平均

对 $e^{-j(D-3)}$ 作正底变换，令 $P_j f=u^{-1}e^{-j(D-3)}(uf)$，$D$ 在 $\rho$ 图读取。给定 $t$，置
$$
               f_t=m(t)/u,\qquad g_j=P_j f_t,\qquad j=1,2,\ldots .
$$
它们是 $\mu$ 上的概率密度。记 $s=e^{-j}$，$p=t-j$，$\mathsf B_s=\{k\in\mathsf G:|k0|<s\}$。有精确式
$$
       u\,g_j=s^{-3}\int_{\mathsf B_s}
                      U_{k^{-1}}p_{e^p l_s(k)}\,dk,\qquad
       l_s(k)=\frac{1-|k0|^2/s^2}{1-|k0|^2}.                        \tag{3}
$$
确实，把 $g^{-1}$ 限制到半径 $s$ 的子球，令 $z=g^{-1}0$，由径向两端点得到
$$
        g^{-1}(sw)=z'+r k(w),\quad
        z'=\frac{(1-s^2)z}{1-s^2|z|^2},\qquad
        r=\frac{s(1-|z|^2)}{1-s^2|z|^2}.
$$
故 $k0=sz$，其在零点的正交部分与 $g^{-1}$ 相同，给定 $z$ 为概率 Haar 旋转。按[群积分的热步公式 (5)](../pulse/orbit.md#一次远距离热步怎样搬动全群平均)，积分权为
$$
        (r/s)^3\frac{d^3 z}{\kappa (1-|z|^2)^3}
               =s^{-3}\frac{d^3(sz)}{\kappa (1-|sz|^2)^3},
                         \qquad \kappa=4\pi/3 .
$$
而 $r/s=l_s(k)$。这就给出 (3)。

对 $\rho$ 一阶非负函数定义
$$
          \mathcal M b=\sup_{j\ge1}
             e^{3j}\int_{\mathsf B_{\exp(-j)}}U_{k^{-1}}b\,dk .
$$
则
$$
                     \rho\{\mathcal M b>L\}\le C L^{-1}
                                             \int b\,d\rho .       \tag{4}
$$
给出局部极大估计的细节。先取有限个 $j$，把超水平集用 $U_h$ 搬动，再对 $h$ 在一只固定的 $\mathsf B_{1/2}$ 积分，左侧只多乘该集合的 Haar 质量。因为球集合对取逆不变，搬动后的各平均为对 $h\mathsf B_s$ 的左平移积分，乘 $s^{-3}$。对几乎每个角样本 $x$，$h\mapsto (U_h b)(x)$ 在所涉群紧段一阶可积。用球心和右旋转坐标，先积去右旋转，这些积分就是双曲球积分，半径 $2\operatorname{arctanh}s$，体积与 $s^3$ 可比。各球均在同一较大紧段中。在超阈值球族中按半径从大到小取极大不交族。三倍球盖住全部所需球心，体积至多增大共同常数倍，故左端的球心体积至多为较大紧段上的积分乘 $C/L$。对 $x$ 积分并用保测性，给出 (4)，最后放开有限个 $j$。这里只用群参数积分的联合可测版本，由一阶强连续及 Fubini 即可，无需对所有群元给出逐样本实现。

## 一份固定的命中事件

取 $0<c<C_0<\infty$ 使 $\{c\le u\le C_0\}$ 有正 $\mu$ 测度。由 (4) 可取充分大的整数 $n_0$，使
$$
     E=\{c\le u\le C_0\}\setminus
            \bigcup_{n\ge n_0}\{\mathcal M p_{e^n}>e^{n/4}\}
$$
仍有正 $\mu$ 测度。这用到 $\int p_{e^n}\,d\rho=1$ 及在所取片上 $d\mu\le C_0^2 d\rho$。对于 $p=t-j$ 充分大，
$$
                    \int_{E\cap\{g_j>e^p\}}g_j\,d\mu
                                              \le C_E e^{-p} .      \tag{5}
$$
在 (3) 中先取 $l_s(k)\ge e^{-p}$。由 (2) 和 $n=\lfloor p\rfloor$，这部分在 $E$ 上至多贡献
$c^{-1}e^{\epsilon(p+1)}e^{p/4}\le e^p/2$ 给 $g_j$。余下部分在 $E$ 上的一阶积分至多为 $C_0 s^{-3}$ 乘所涉群元的 Haar 质量，因为 $\int U_{k^{-1}}p_{e^p l_s(k)}\,d\rho=1$。在 $k0=sz$ 坐标，该条件要求 $1-|z|^2<e^{-p}$，故积分至多 $C C_0 e^{-p}$。在 (5) 的集合上，此余项至少为 $g_j/2$，即得。

从 $X_0\sim f_t\,d\mu$ 按 $P_1$ 链行走，令 $H=\inf\{j\ge1:X_j\in E\}$。记链律为 $\mathbb Q_t$，则
$$
            \lim_{M\to\infty}\sup_{t\ge0}
                       \mathbb Q_t(|H-t|>M)=0 .                    \tag{6}
$$
先证不太早。取 $K>1$ 使
$$
             \delta_K=\sup_{\mu(A)\le K^{-1}}
                       \|\mathbf1_A P_1\|_{2\to2}<e^{-2}
$$
可行，因 $P_1$ 二阶紧。给定正整数 $J$，取 $N=\lfloor t\rfloor-J$。以下只考虑 $N\ge1$。由[一次长热步的上鞅估计](orbit.md#用一次长热步判别增长)，
$$
          \mathbb Q_t(\exists\,1\le j\le N:\ g_j(X_j)\le K)
                           \le K\int(1\wedge g_N)\,d\mu .
$$
右侧先取 $t\to\infty$ 上极限再送 $J\to\infty$ 为零。确实由 (2) 可把 $t$ 换成 $\lfloor t\rfloor$ 至多损失 $e^\epsilon$ 倍，再用[远距离极限 (6)](../pulse/orbit.md#一次远距离热步怎样搬动全群平均)取 $A=e^J$。

其余路径在第 $j$ 至 $N$ 步内均命中 $\{g_i>K\}$，每个集合的 $\mu$ 测度至多 $1/K$。在第 $j$ 步若有 $g_j(X_j)\le e^{t-j}$，该段路径的概率至多为 $e^{t-j}\delta_K^{N-j}$，因为第 $j$ 步的起始密度是 $g_j$，而平稳律上的连续命中概率至多 $\delta_K^{N-j}$。若 $g_j(X_j)>e^{t-j}$，由 (5)，命中 $E$ 的概率至多 $C_E e^{-(t-j)}$。因此固定 $J$ 后，只对 $1\le j\le N-B$ 求和，所得两项上界至多
$$
           e^{J+1}\sum_{d\ge B}(e\delta_K)^d
                         +C_E\sum_{d\ge B}e^{-J-d}.
$$
先取 $J$ 使上鞅费用小，再取 $B$，得
$\lim_{M\to\infty}\limsup_{t\to\infty}\mathbb Q_t(H<t-M)=0$。

再证不太迟。按同一远距离极限取 $A=1$ 和 (2)，$g_{\lfloor t\rfloor}$ 在 $t\to\infty$ 时一致可积。平稳律下，连续 $B$ 步都避开 $E$ 的概率趋零。例如令 $\gamma>0$ 为 $P_1$ 的谱隙下界，即在常数正交补上范数至多 $1-\gamma$。则
$$
            \|\mathbf1_{E^c}P_1\mathbf1_{E^c}\|_{2\to2}
                                             \le1-\gamma\mu(E)
$$
由常数投影及 $P_1$ 半正定即得。以 $g_{\lfloor t\rfloor}$ 为起点先截幅再放开，结论仍成立。在有界的 $t$ 段，起点 $f_t$ 由 (2) 也一致可积，故 (6) 对全部 $t\ge0$ 成立。这里可以只读由 $E$ 和可数次 $P_1$ 生成的事件域，所用的路径概率都等于相应的有限乘子极限。

## 撤销平均

恢复原记号 $m(t)$，记上述平滑版本为 $\widetilde m(t)$。以
$$
            L_n=E_{u\,d\rho}\!\left[
                       \mathbb P_{X_0}(H=n)\mid\mathcal I\right]
$$
记录从给定样本起步的命中时间在不变事件域的条件概率。这里 $u\,d\rho$ 是概率，等价于平稳律 $\mu$，所以 $\sum L_n=1$。因 $\widetilde m(t)\,d\mu/u=\widetilde m(t)\,u\,d\rho$，(6) 说
$$
             \lim_{M\to\infty}\sup_{t\ge0}
             \int \widetilde m(t)\sum_{|n-t|>M}L_n\,d\sigma=0 .
$$
由[不变事件上的概率算子 (2)](../pulse/casimir.md#概率算子)，
$$
       \Pi_1 m(t)=\int_0^\infty 2(e^{-b}-e^{-2b})m(t-b)\,db
                                                  \le C\widetilde m(t).
$$
故上一极限对原来的 $m(t)$ 和 $L'_n=\Pi_1 L_n$ 成立，由正自伴性配对即可。$L'_n\ge0$，和为一。定义 $\tau$ 为首次使 $\sum_{n\le\tau}L'_n\ge1/2$ 的整数。只要 $|\tau-t|>M$，在 $|n-t|>M$ 上就有至少一半的概率，立即得到 (1)。

## 一整段频率的同时逼近

在 $L^1(\sigma)$ 内置
$$
            w_{\omega,T}=\frac1T\int_0^T e^{-i\omega t}m(t)\,dt .
$$
对任一 $\varepsilon>0$，有 $\omega_0>0$ 使
$$
              1\ge\|w_{\omega,T}\|_1\ge1-\varepsilon
                 \qquad(T>0,\ |\omega|\le\omega_0).                 \tag{7}
$$
确实与 $e^{i\omega\tau}$ 相乘后积分，离一至多为
$|\omega| M+2\sup_{t\ge0}\int_{|\tau-t|>M}m(t)\,d\sigma$。由 (1) 即得。对 $0<s\le1$，写 $\lambda_s(\omega)=\int(sl)^{i\omega}\,d\nu_s(l)$。由同一概率算子公式移积分端点，得
$$
        \|(\Pi_s-\lambda_s(\omega))w_{\omega,T}\|_1
                    \le\frac2T\int |\log(sl)|\,d\nu_s(l) .
$$
因而对每一固定的 $0<|\omega|<\omega_0$ 和 $\varepsilon<1$，获得整个概率算子族的共同近似本征向量，误差在 $s$ 有正下界时一致。可减去积分，因该常数的模至多 $2/(T|\omega|)$。特别[低频障碍 (5)](frequency.md#两种一阶排除检验)可把上极限换成下极限，只须逐 $n$ 取 $\omega=2/\sqrt{5n}$。

(1) 还有一个定量后果。对任意 $0<\eta<1$，可取足够大的 $A$，对所有 $N$ 和 $|t_j-t_k|>A$ 的任意非负时间列，
$$
         \left\|\sum_{j=1}^N c_j m(t_j)\right\|_1
                    \ge (1-\eta)\sum_{j=1}^N|c_j| .
$$
在互不相交的事件 $|\tau-t_j|\le A/2$ 上分别取常数相位测量即可。因此调和入口的必要条件是整条尺度曲线在不变事件上已能分辨任意多份远离的尺度。仍未由真实保球角测度排除这种现象。
