# 共享一端的三点积中减去一阶项

研究推导，待复核。以下几页考察 $L$ 略大于 $N$ 时的周期磁化率穿越。仍使用[附加常数模探针](torus.md)。需先在[三标签的估计](recenter.md)中减去主项，然后单独比较局部的几项。这里将 $N\ge L$ 改为
$$
     N^{99/100}\le L\le N^{1+\lambda},\qquad \lambda=10^{-6},         \tag{1}
$$
仍取充分大偶数边长，$N$ 充分大，$L^2/A\le\chi\le A L^2$，$0\le h\le A/L^2$，$A$ 固定。所有衰减幂只为说明范围确实越过线性。$\lesssim_*$ 仍允许乘 $\log^C(2L)$。

## 先前计算的适用范围

在此范围仍有
$$
 \epsilon=\|g-U/b\|_\infty\lesssim_* N^{-99/100},\qquad
                   |\bar K-(D_0^*-1)|\lesssim_* N^{-99/100}.        \tag{2}
$$
这里 $D_0^*$ 只取决于 $b$。说明推论所需的改动。

* [初始上界 (3) 至 (6)](torus.md#选取质量的恒等式)不变，$r_0\asymp\sqrt N$。在[三标签 (1)](recenter.md#两条边)只须较小尺度 $s\lesssim\sqrt N$，于是其测试半径 $c_1\sqrt s$ 仍可用，较大尺度 $d$ 可到 $L$。
* 故该文 (4) 仍成立，因原测试中的活动间距 $u\lesssim\sqrt N$。再用[第一次卷积 (3) 至 (6)](calibrate.md#先消掉随位置不变的系数)，得
    $$
       \|g-G\|_\infty\lesssim_* N^{-1}+L/N^2,\qquad
                       |a|\lesssim_* N^{-1}.
    $$
    由 $\|G-U/b\|_\infty\lesssim L^{-1}$，及[行和 (3)](recenter.md#一条端点展宽的边在原点)即得 (2)。

因此在 (1) 下，[真实二点测试](torus.md#在真实二点上取对角测试)的 (7) 至 (9) 可以用到半径 $N^{3/5}$。那里的证明只要求 $r\le L/100$ 及 $\epsilon r$ 充分小。务必保留[插边方程 (10)](torus.md#插入边的方程)的误差系数 $O(1/N)$，测试半径大于 $\sqrt N$ 时不能用 $O(1/r^2)$ 替代。

## 三标签平均的主项

沿用[两条边](recenter.md#两条边)的 $\alpha=(0,y),\gamma=(z,w)$。令 $y,z,w$ 取任意中心、宽度是 $s,s,d$ 的光滑平均，排列任意。若 $1\le s\le C N^{3/5}$，$s\le d\le L$，则
$$
 \boxed{\qquad
   \left|\operatorname{Av}
      \big(H_{\alpha+\gamma}(0)-(D_0^*-1)F_\gamma(0,y)\big)\right|
             \lesssim_* \frac1{d s^{1+1/16}} .
              \qquad}                                               \tag{3}
$$
以下取 $s$ 大，较小的 $s$ 用指定 $d$ 标签的粗界。仍记 $a_1$ 为 $y$ 的宽度，$b_1$ 是 $z,w$ 中较大的宽度，$a_1 b_1=d s$。先将三标签权分离，在两条边分属两个因子的乘积中，可对两边分别取平均。

### 对角项与近对角的响应

重新估单次插边的 $D$，在其自身方程上用测试半径 $r_0\asymp\sqrt N$，得到
$$
 \begin{aligned}
   |\operatorname{Av} D_\alpha(p)|
        &\lesssim_* a_1^{-1}(\langle p\rangle^{-2}+s^{-5/6}),\\
   |\operatorname{Av} D_\gamma(p)|
        &\lesssim_* b_1^{-1}s^{-5/6}.                                \tag{4}
 \end{aligned}
$$
和[单次插边定位 (2)](recenter.md#一条边时的定位)相比，需把活动接触端的行和先按该端窗口平均。宽度 $v$ 时在任意 $v$ 盒内 $\langle x-p\rangle^{-2}$ 的均值至多 $C/v^2$。于是 $\alpha$ 的活动接触给 $C/a_1^2$。$\gamma$ 的接触分别给 $C/(s^2 b_1)$ 和 $C/(b_1^2 s)$，均足够。分部及 $N^{-1}$ 误差相对于指定腿上界只花 $O(N^{-1/2})=O(s^{-5/6})$。

进一步
$$
      |\operatorname{Av} F_\gamma(p,l)|\lesssim_*
               b_1^{-1}\min(1,\langle p-l\rangle s^{-1/3}) .         \tag{5}
$$
先在全图用 $C/b_1$ 的粗界。由[插边式 (10)](torus.md#插入边的方程)和 (4)，在固定 $l$ 时，
$$
                  |W_p\operatorname{Av} F_\gamma(p,l)|
                           \lesssim_* b_1^{-1}s^{-5/6}.
$$
两处接触按窗口的 $s^{-3},b_1^{-3}$ 点权与另一窗口的二点上界相乘即可，误差照旧指定较宽端。在半径 $s^{1/3}$ 的盒中，离散内点一阶差分由函数上界除以半径加上方程右端上界乘半径控制。由截断格林核分部即得，见[局部常数的相消](local.md#消去局部常数)。因 $F_\gamma(l,l)=0$，沿路求和给 (5)。

### 两次插边时各项的代价

在 $I=\alpha+\gamma$ 的方程中，以 $R=\lfloor s^{7/10}\rfloor$ 作测试。以下费用都除过共同的 $1/(ds)$。

* 分部和误差由[第二遍测试](recenter.md#再取一次对角)至多为 $C\sqrt s (R^{-1}+R/N)$。活动端的接触至多花 $C R/s^2$。
* 在 $D_\gamma F_\alpha$ 及 $D_\alpha F_\gamma$ 中，(4) 的平坦项只花 $O_*(R s^{-5/6})$。余下的峰由 (5) 给出代价
    $$
          \sum_{p,l}|T'_{pl}|\langle p\rangle^{-2}
                        \min(1,\langle p-l\rangle/s^{1/3})
                      \lesssim_* s^{-1/6}+\epsilon R .
    $$
    对原测试，外半径 $v$ 的层在乘最小值前至多 $C/v$，因为对间距 $u\lesssim v$ 可先按 $l$ 求 $O(u^3)$ 个位置再将 $\langle p\rangle^{-2}$ 求和得 $O(v)$。分 $v\le s^{1/6}$ 与其外。测试中心平移后，不乘最小值仍有同样的每层上界，由 $\nu-\mathbf1_0$ 的总质量给第二项。
* 固定端的接触为 $\sum_l T'_{0l}\operatorname{Av}F_\gamma(y,l)$。将 $l$ 平移回零时用原权的变化，损失至多为 $C\min(1,|l|/s)$ 倍的同类光滑窗口。权变动后仍用[第四个标签的展宽](recenter.md#再取一次对角)，故在所用单位下总费用至多 $C/s$，第零行有一致有界的一阶绝对矩。行和替换成 $D_0^*$ 的损失至多 $C(\epsilon+R^{-2})$。从 $D$ 中减回 $H$ 时，这一端恰好还要减一次 $F_\gamma(0,y)$，其它接触仍付活动端的费用。

所有列出的费用都至多 $O_*(s^{-1/16})$。乘回共同因子得 (3)。

## 再用一次较大半径

取 $r=\lfloor N^{3/5}\rfloor$。对一条边 $e=(0,x)$ 用此半径的 $D_*$，令 $R_h(x)=D_e(0)-D_*g(x)$。在[校准式 (7)](calibrate.md#保留全格修正)中保持第一遍的粗误差，得到对任意尺度 $d$ 的光滑窗
$$
     \left|\sum_x\rho(x)(R_h(x)+F(x))\right|
                     \lesssim_* \frac{\epsilon}{d^2}+\frac1{N d}
                                  +\frac1{L^3}.                       \tag{6}
$$
确实[展宽端点 (4)](recenter.md#一条端点展宽的边在原点)证明中，分部只花 $O_*((r^2 d)^{-1})$，其它项保留 $O_*((N d)^{-1})$。所用 (1) 的三标签粗界已由本页 (3) 和 $|\operatorname{Av} F_\gamma(0,y)|\lesssim 1/(ds)$ 给出。接触源还原成全格时，仍用每行的界和窗口二阶差分。费用是 $O_*(\epsilon/d^2+1/(r^2 d)+1/L^3)$，其中若使用光滑截断 $U/b$，可将 $\epsilon$ 替换为 $\epsilon+1/L$。以下将 $\epsilon$ 在上界中一律放大到 $\epsilon+1/L$，仍满足 (2)。
