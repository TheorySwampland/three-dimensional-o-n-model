# 只用管内空事件改变全局奇偶

**研究定理，推导待复核。** 取原 GG、任意质量 $t$ 的给定单侧真空，固定 $s>t$，$u=(s-t)/2$。点表 $q$ 中性，$S_t(q)$ 表逐点定标的真实配对。改权的分母总用同一质量表的无荷真空。下文的 $s$ 齐次律按 $s-$ 读。固定 $q$ 后先去格距，再作以下三维耗尽。

## 一枚全局二值变量

第一份从 $t$ 出发，在 $Q_L$ 内改成 $s$，保留 $q$。第二份就是 $t$ 真空。用[质量差点过程](mark.md#结论)，$u$ 在盒外取零，记其总奇偶为
$$
                        \chi_L=(-1)^{\mathcal N_L(Q_L)} .
$$
则 $(\mathcal N_L,\chi_L)$ 在局部点过程和一个符号的联合意义下有唯一极限 $(\mathcal N,\chi)$，且
$$
                   \alpha=E\chi=\frac{S_t(q)}{S_{s-}(q)} .
                                                                    \tag{1}
$$
不应在无穷体积将 $\chi$ 定义成全部点数的奇偶。

令 $0\le v\le u$ 有界紧支。在给定 $\mathcal N$ 后，每点以 $v(x)/u$ 的概率独立保留，$E_v$ 表一个也未保留的事件。则
$$
 \boxed{\quad
             E[\chi\mid E_v]
                 =\frac{S_{t+v}(q)}{S_{(s-)-v}(q)}\in[\alpha,1].
         \quad}                                                     \tag{2}
$$
这里 $S_{(s-)-v}$ 表从 $s-$ 作局部质量改动 $-v$。特别 $v=u\mathbf1_D$ 时，$E_v=\{\mathcal N(D)=0\}$。当 $q\ne0$，$v$ 在正测度集上非零，左端严格大于 $\alpha$。

**证明。** 对 $f-1$ 有界紧支，写 $\Phi_f=\prod_{\mathcal N} f$ 及 $v=u(1-f)$。令 $\mathbb E_{r,p}$ 表质量 $r$、外荷 $p$ 下自身归一的热场期望。有限盒中先用[计数的生成式 (1) 及交换式 (4)](mark.md#换一部分质量)，把有 $\chi_L$ 的母函数中的 $f$ 在整只 $Q_L$ 变为 $-f$，再将全部 $Q_L$ 交换后剩下的改动移到有限支撑。由[点表耗尽 (1)](fill.md#中性点组)，两式趋于
$$
 \begin{aligned}
            E\Phi_f&=
              \mathbb E_{s-,q} e^{T(v)/(2e)}
                       \,\mathbb E_{t,0} e^{-T(v)/(2e)},\\
      E[\chi\Phi_f]&=
           \alpha\,\mathbb E_{s-,0} e^{T(v)/(2e)}
                       \,\mathbb E_{t,q} e^{-T(v)/(2e)} .
 \end{aligned}                                                       \tag{3}
$$
共同加法中心的常数相消。局部点数的指数矩给紧性，两式确定带两个符号的限制律，令 $f=1$ 得 (1)。用 $f=1-v/u\in[0,1]$，第一式严格正。两式之商就是 (2)，由[局部质量序](dose.md#热场的随机序)及[非零点表严格响应](dose.md#结论)有下界及严格性，上界也由条件期望直接得到。

更一般地，$f\le1$ 实有界时，两式都严格正，且
$E[\chi\Phi_f]\ge\alpha E\Phi_f$。特别可取 $f=-1$ 于一个有界子区，在其外为一。在 $f=1$ 取一阶导得
$$
      -\operatorname{Cov}(\chi,\mathcal N(D))
          =\alpha u\big(D_{t,q}(\mathbf1_D)
                            +D_{s-,q}(\mathbf1_D)\big) ,            \tag{4}
$$
其中 $D_{r,q}$ 为[点表局部热剂量](dose.md#结论)。当 $q\ne0$，在每个有正体积的有界区域，奇类的条件期望点数严格多于偶类。两类都有正概率，因为 $0<\alpha<1$，后一严格性已由 (2) 给出。

## 固定横截面

取 $q=b(\delta_0-\delta_{R e_0})$，$b\ne0$。对每个 $R$ 先按上节定义整份概率。记 $\chi=\chi_{b,R}$，$\alpha=\alpha_{b,R}$。令 $v(x)=\mathbf1_{[0,R]}(x_0)v_0(x_\perp)$，其中 $v_0$ 为有界紧支横截面表，$0\le v_0\le u$。则
$$
 \boxed{\begin{aligned}
     -\lim_{R\to\infty}\frac1R\log \alpha_{b,R}
                     &=m_b(t)-m_b(s-),\\
     -\lim_{R\to\infty}\frac1R\log E[\chi_{b,R}\mid E_v]
                     &=M_{b,t}(v_0)-m_b(s-),\\
    K_b(v_0):=\lim_{R\to\infty}\frac1R
                \log\frac{E[\chi_{b,R}\mid E_v]}{\alpha_{b,R}}
                     &=m_b(t)-M_{b,t}(v_0).
 \end{aligned}}                                                      \tag{5}
$$
第一行用[点源的谱底](../current/visible.md#点词与谱底)。第二行用[一枚点荷的静态读法 (2)](point.md#结论)及[降低有限横截面的质量不改谱底](static.md#两种次序)，分母在 $s-$ 侧的改动非正，故仍读 $m_b(s-)$。最后一行也说明，改变参考上端 $s$、同时调整稀释概率使 $v_0$ 不变，所读的增益不变。

取 $D_W$ 为横向边长 $W$ 的中心正方形，$v_0=\lambda\mathbf1_{D_W}$，$0<\lambda\le u$。则
$$
        \lim_{W\to\infty}K_b(v_0)=m_b(t)-m_b((t+\lambda)-).
$$
这里 $\lambda=u$ 完全不需随机稀释。对任意 $t$ 可以选 $s$ 足够大使质量中点落入[全荷有序开半轴](../match/phase.md#点荷的有序判据)。用这种选择，记 $K_b(W)=K_b(u\mathbf1_{D_W})$。由[大荷与横截面的两种次序 (1)](reservoir.md#大荷和横截面的次序)，
$$
 \boxed{\quad
  \lim_{W\to\infty}K_1(W)=m_1(t),\qquad
  \lim_{b\to\infty}\lim_{W\to\infty}\frac{K_b(W)}b=h_*(t),\qquad
  \lim_{b\to\infty}\frac{K_b(W_b)}b=0\quad(W_b=o(\sqrt b)).
      \quad}                                                        \tag{6}
$$
$K_1(W)>0$ 在某个有限 $W$ 出现，当且仅当 $m_1(t)>0$。这里 $K_b(W)$ 都只读**正概率事件** $\{\mathcal N([0,R]\times D_W)=0\}$ 对全局奇偶的改变。空事件的概率本身可以按管体积指数小。

## 在同一套可观测量上比较

在 (6) 的参考上端下，若 $m_1(t)>0$ 且 $h_*(t)=0$，则存在 $W<\infty$ 使 $K_1(W)>0$，同时
$$
              \lim_{b\to\infty}\sup_{V>0}\frac{K_b(V)}b=0.
$$
这是质量序、(6) 及 $0\le K_b(V)\le m_b(t)$ 的直接结果。因而排除这种分离可以只研究大荷下**空事件**能否恢复正比例的单位增益。若只会在固定宽度下叠加，这个方向不会给出所需的不等式，由 (6) 的末项即可看出。式 (4) 的局部严格性也不蕴含这种比例。
