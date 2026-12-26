# 有界标记的原格观测在磁化率单位只保留第一谐波

三维最近邻自由 XY 在 $\beta_\chi$。取[多荷余项](residual.md)的尺度
$$
  X_s/s^3\le C(L/s)^p X_L/L^3\quad(1\le s\le L),\qquad 1<p<3/2 .
                                                                    \tag{1}
$$
在边长 $O(L)$ 盒内任意点表 $I$ 上工作。无需全格距收敛、热迹或给定外角的混合速率。

## 实验

给每个点 $i$ 一概率 $\omega_i(dz)$。在该点读标记，给定原角 $\theta_i$ 的标记密度为 $p_i(\theta_i,z)$，要求
$$
  0\le p_i\le M,\qquad
   \int p_i(\theta,z)d\omega_i(z)=1,\qquad
   \int p_i(\theta,z)\frac{d\theta}{2\pi}=1.
$$
末式只是取单点真实边缘为参考。各点可不同。令
$$
 \begin{split}
       e(\theta)&=(\cos\theta,\sin\theta),\\
       b_i(z)&=2\int e(\theta)p_i(\theta,z)\,\frac{d\theta}{2\pi},\\
       B_i^*B_i&=\int b_i(z)b_i(z)^{\mathsf T}\,d\omega_i(z).
 \end{split}
$$
对给定的 $t\ge0$ 比较两种报告，所有点间的噪声都相互独立。

* 在每点读 Poisson$(t/X_L)$ 次上述标记，并给出次数。重复时在给定同一个原角后独立抽取。
* 在每点读 $\sqrt{t/X_L}\, B_i s_i+N_i$，其中 $N_i$ 是标准二维高斯。

记 $D_{\rm P},D_{\rm G}$ 为报告边缘对纯参考的相对熵，参考分别用同样次数、独立 $\omega_i$ 标记和标准高斯。$Q_k^{\rm P},Q_k^{\rm G}$ 为按真实报告抽取 $k$ 份条件独立的**完整原格样本**再平均报告所得的律。对任意固定整数 $k\ge2$，有 $\eta,\delta>0$ 使

$$
 \boxed{\qquad
    |D_{\rm P}(t)-D_{\rm G}(t)|
       +\|Q_k^{\rm P}(t)-Q_k^{\rm G}(t)\|_{\rm TV}
         \le C_k L^{-\delta},\qquad 0\le t\le L^\eta .
      \qquad}                                                       \tag{2}
$$

特别地，若 $b_i$ 全为零，原报告相对于独立标记的相对熵及对完整原格按报告重抽的效应都按幂消失，即使读取总数随 $L$ 增长。若 $p_i$ 是确定有限分箱的读值，要求各非空格概率有固定正下界。此时可直接以概率 $1-e^{-t/X_L}$ 独立保留读值。连续真角还需[单点刷新](raw.md)。

## 只需检查哪些磁和

对一般先验 $\mu$ 写 $a_i(x,z)=p_i(x,z)-1$，高斯输入为 $u_i(x)$，二者有统一上界。后文也适用于 $p_i$ 依赖原格样本的其它坐标。设以下量在独立样本下满足
$$
 \begin{aligned}
  F_2(x,x')&=\frac1{X_L}\sum_i\left[
      \int a_i(x,z)a_i(x',z)d\omega_i(z)-u_i(x)\cdot u_i(x')\right],\\
  F_j(x^1,\ldots,x^j)&=\frac1{X_L}\sum_i
            \int\prod_{l=1}^j a_i(x^l,z)d\omega_i(z)
                         \quad(3\le j\le k+3),\\
  \|F_j\|_{L^n(\mu^{\otimes j})}&\le C n L^{-\epsilon}\qquad(n\ge1).
 \end{aligned}                                                       \tag{3}
$$
并假设 $D_{\rm G}(t)\le C t(1+t)^p$。那么下文证明 (2)。当 $k=2$ 时仍取到五份独立样本。

在原角标记模型中 $u_i=B_i s_i$，(3) 由[多荷余项 (2)](residual.md)立即得到。确实，$F_j$ 对每份角分别没有常数项，$j\ge3$ 时自动只含可删项。$F_2$ 中两边同时取第一谐波的结果恰被 $u_i\cdot u'_i$ 消去。各点的核有一致上界，不要求 Fourier 绝对可和。对数代价 $D_{\rm G}$ 由[分带相对熵 (5)](posterior.md)给出。

## 先比较相对熵

对 $v\in[0,1]$，在同一先验上同时给 Poisson 参数 $vt/X_L$ 和高斯精度 $(1-v)t/X_L$。记混合实验的相对熵为 $D_v(t)$，给定报告后的单样本律为 $\nu$，横线表示此条件平均，$Q_{j,v}$ 是后验 $j$ 抽样。由[后验熵 (4)](posterior.md)，
$$
     \mathbb E_{Q_{j,v}} |F_j|
             \le C_k L^{-\epsilon}(1+D_v(2t)).                     \tag{4}
$$
沿 $v$ 用同页 (2) 分别求导，得到
$$
 \partial_v D_v(t)=\frac{t}{X_L}\sum_i\mathbb E
           \left[\int\overline p_i\log\overline p_i\,d\omega_i
                              -\tfrac12|\overline u_i|^2\right].
$$
用 $(1+x)\log(1+x)=x+x^2/2-x^3/6+O_M(x^4)$，余项在 $-1\le x\le M-1$ 成立。一次项积分为零，二、三次项给 $F_2/2,-F_3/6$ 的后验平均。四次余量用 $F_4$ 的后验平均，因 $\overline a_i^4$ 非负，求和以后才取绝对值。由 (4) 有
$$
        |\partial_v D_v(t)|
                 \le C t L^{-\epsilon}(1+D_v(2t)).                 \tag{5}
$$

令 $A(t)=\sup_{v\in[0,1]} D_v(t)$。沿 $v$ 积分给
$$
   A(t)\le C t(1+t)^p+C t L^{-\epsilon}(1+A(2t)).
$$
固定 $m$ 使 $m\epsilon/2>p+2$，取 $t\le2L^\eta$、$\eta<\epsilon/4$。前 $m$ 次倍增的递推系数对充分大 $L$ 均至多 $L^{-\epsilon/2}$。最后用逐个信号的粗界 $A(2^mt)\le C_m t L^3/X_L\le C'_m t L^p$，故
$$
                         A(t)\le C''t(1+t)^p.                       \tag{6}
$$
再取 $\eta(2+p)<\epsilon/2$。由 (5) 得 $D_{\rm P},D_{\rm G}$ 的幂次比较。

## 所有固定份数的后验

对 $k$ 份条件独立样本，记 $a_i^j=a_i(x^j,z)$、$\Delta_i^j=a_i^j-\overline a_i$。沿 $v$ 增加 Poisson 的部分，给 $Q_{k,v}$ 的导数贡献为对 $\nu^{\otimes k}$ 乘
$$
        \frac{t}{X_L}\sum_i
             \int\left[\frac{\prod_{j=1}^k p_i(x^j,z)}
                                   {\overline p_i(z)^{k-1}}-1\right]
                               d\omega_i(z)
$$
再平均当前报告。确实新标记按密度 $\overline p_i$ 产生，每份后验乘以 $p_i/\overline p_i$。零分母时更新项取零。展开分子，常项 $\overline p_i-1$ 和一次项积分都为零。故只余
$$
        \frac{t}{X_L}\sum_i
          \sum_{\substack{J\subset\{1,\ldots,k\}\\|J|\ge2}}
                 \int\frac{\prod_{j\in J}\Delta_i^j}
                              {\overline p_i^{|J|-1}}d\omega_i .     \tag{7}
$$

沿 $v$ 降低高斯精度的贡献，在 $\nu^{\otimes k}$ 内是
$$
     -\frac{t}{X_L}\sum_i\sum_{j<l}
                  (u_i(x^j)-\overline u_i)\cdot
                  (u_i(x^l)-\overline u_i).
$$
这是每份后验概率鞅相乘的二次变差。先在有界乘积测试上算，固定格距下信号有界，增量公式按单调类延至任意有界联合测试。两参数可用独立的增量，故沿射线差分取两偏导之差。若有零似然，(7) 的可积性由下段同一估计得到，亦可先将 $p_i$ 与均匀参考作小混合再趋零。

对每个 $h=|J|\ge2$，将 $(1+x)^{1-h}$ 在零点取到三次多项式，余项在 $-1<x\le M-1$ 上至多为
$$
                       C_{k,M}\frac{|x|^4}{(1+x)^{h-1}} .
$$
在 (7) 用 $x=\overline a_i$。取条件期望后因
$$
                 \mathbb E_{\nu}|\Delta_i^j|\le2\overline p_i
$$
且各份独立，余项的一范数至多收取 $C_{k,M}\overline a_i^4$。再次由 (4) 的 $F_4$ 处理。每个多项式项中，先展开 $\Delta_i^j$，每出现一次 $\overline a_i$ 用一份新的独立后验样本。这样次数等于 $h$ 加分母多项式的相应次数，从二到 $k+3$ 不等。当次数二时和高斯项合并，正好是按同样方式展开中心化的 $F_2$。其余均是 $F_j$。对原有 $k$ 份样本取任意模至多一的联合测试，**先完成所有位置的有号求和**，再对测试取模。未用的样本可积掉。故这些项的总变差范数都由 (4) 控制，不需要任何单点预测的一致下界。

结果为
$$
             \|\partial_v Q_{k,v}\|_{\rm TV}
                \le C_k t L^{-\epsilon}(1+D_v(2t)).
$$
这里也可只按两端 $v$ 的积分式理解。结合 (6) 即得 (2)。
