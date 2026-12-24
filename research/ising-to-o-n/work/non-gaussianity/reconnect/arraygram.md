# 两份条件副本的 Appell 投影与临界幂

**研究推导，待复核。** 在[未来面行和](arrayline.md)中，利用一对独立副本，把任意定阶条件 Appell 多项式降一次。将[阵列估计](array.md)中 $d/2-1/20$ 的指数改成 $(d-1)/2+3\eta/2+\epsilon$。这里未越过 $(d-1)/2$。

## 结论

沿用所引两页的模型、记号及时间范围。固定时刻，向量 $A$ 的条件中心化为 $X=A-E_s A$。对 $a\ge1$，令 $\mathcal A^{[a]}_k$ 为 $a$ 份独立 $X$ 之和的条件 Appell 张量，具体定义为
$$
    \mathcal A^{[a]}_k(w)=
            \left.\nabla_t^{\otimes k}
                \frac{e^{t\cdot w}}{(E_s e^{t\cdot X})^a}\right|_{t=0}.
$$
以 $\Gamma_{k,s}^{[a]}$ 表示 $\mathcal A^{[a]}_k$ 作用在这个和上的条件二阶矩算子，张量空间用欧氏内积。则对任意固定整数 $a,k\ge1,\ d\ge3$ 和任意固定 $p\ge1,\epsilon>0$，
$$
 \boxed{\begin{aligned}
    \left\|\sup_s\|\Gamma_{k,s}^{[a]}\|_{\rm op}\right\|_p
                       &\lesssim m^{(k-1)/2+3\eta/2+\epsilon},\\
    \left\|\sup_s\|\kappa_{d,s}\|_{\rm HS}^2\right\|_p
                       &\lesssim m^{(d-1)/2+3\eta/2+\epsilon}.
       \end{aligned}}                                                \tag{1}
$$
带号窗仍然允许。先证非负系数，最后对每个窗口分正负两份再作取差的张量线性映射即可。下文用 $\Lambda_s$ 表任意满足 $\|\sup_s\Lambda_s\|_p\lesssim_{p,\epsilon}m^\epsilon$ 的非负因子，允许随固定次数和矩阶而改变。

## 方向上的粗高矩

记 $B$ 为 $a$ 份条件独立的 $X$ 的和。对任意张量 $v$ 和固定 $l\ge0,\ r\ge1$ 有
$$
       \|\langle v,\mathcal A^{[a]}_l(B)\rangle\|_{2r\mid s}
                            \le \Lambda_s m^{l/4}\|v\|_{\rm HS}.     \tag{2}
$$
取整数 $r$ 即可。确实[两个副本内积 (4)](array.md#两份独立的张量及交换量)及其证明给出
$$
       \|E_s B^{\otimes j}\|_{\rm HS}\le\Lambda_s m^{j/4}
$$
对任意固定 $j$ 成立，只需将内积拆成 $a^2$ 项。展开 $\mathcal A_l^{[a]}$ 的 $2r$ 份张量积再取条件期望，每项为上述若干矩张量的张量积重排，总阶 $2rl$。将此期望张量与 $v^{\otimes 2r}$ 作 Cauchy 即得 (2)，右侧的 $\Lambda_s$ 可以对全部方向共用。

## 降一次

再取一份独立的 $B'$。有恒等式
$$
    \mathcal A_k^{[a]}(B)
      = E_s[(B-B')\otimes\mathcal A_{k-1}^{[2a]}(B+B')\mid B].
                                                                    \tag{3}
$$
事实上生成函数的一个偏导恰为
$$
 \partial_i\frac{e^{t\cdot B}}{E_s e^{t\cdot B}}
    = E_s\left[(B_i-B'_i)\frac{e^{t\cdot(B+B')}}{(E_s e^{t\cdot B})^2}
                                                   \ \middle|\ B\right].
$$
在原点再求其余偏导即可。

给定单位张量 $v$，按首个坐标写成切片 $v_i$，记 $W_i=\langle v_i,\mathcal A_{k-1}^{[2a]}(B+B')\rangle$。将两份 $B,B'$ 中的 $a$ 份输入逐一配对，各给出对应的逐点振幅无序对，开关同样按无序对给出。$W_i$ 在这些资料下已知。记
$$
                Z_{ij}=\tfrac12 E_s[(B_i-B'_i)(B_j-B'_j)
                                                  \mid\text{无序对}].
$$
每一对副本的差都在给定无序对后中心化，跨对项消失。故 $Z_{ij}$ 是 $a$ 份非负[交换量](array.md#两份独立的张量及交换量)之和，$E_s Z_{ij}=a C_{ij,s}$。条件 Jensen 用在 (3)，再用 $2W_iW_j\le W_i^2+W_j^2$，得到
$$
     \langle v,\Gamma_{k,s}^{[a]}v\rangle
         \le 2E_s\sum_{i,j}Z_{ij} W_iW_j
         \le 2E_s\sum_i W_i^2\sum_j Z_{ij}.                         \tag{4}
$$

逐行的一次矩至多为 $m^{3\eta/2}\Lambda_s$，由[行和 (1)](arrayline.md#未来整面条件协方差的行和)。二阶范数至多为 $\sqrt m\,\Lambda_s$，直接在无序对投影前对 $B_i-B'_i$ 和 $\sum_j(B_j-B'_j)$ 用条件 Hölder 及[窗口总量 (2)](array.md#窗口总量)。因此对 $r\ge2$ 和 $r'=r/(r-1)$，
$$
           \left\|\sum_j Z_{ij}\right\|_{r'\mid s}
                    \le m^{3\eta/2+1/r}\Lambda_s.
$$
将此式和 (2) 代入 (4)，取 $r>2/\epsilon$ 并用 $\sum_i\|v_i\|_{\rm HS}^2=1$，即得 (1) 首式。

## 余下的标签

取 $a=1$，用[后验生成函数的二阶导数](array.md#在最远一对保留交换)，对任意 $i,j$ 有
$$
      \kappa_{d,s}(i,j,\cdot)
            =E_s[Z_{ij}\mathcal A_{d-2}^{[2]}(X+X')].
$$
按单位张量取方向并用 Cauchy，得到
$$
         \|\kappa_{d,s}\|_{\rm HS}^2
            \le \|\Gamma_{d-2,s}^{[2]}\|_{\rm op}\sum_{ij}E_s Z_{ij}^2.
$$
对所有 $i,j$ 和任意固定充分大的 $l$ 有 $\|Z_{ij}\|_{l\mid s}\le\Lambda_s$。以此与一次矩插值，$E_s Z_{ij}^2\le \Lambda_s C_{ij,s}^{1-\epsilon'}$，$\epsilon'>0$ 任意。由 $\sum C_{ij,s}\le m\Lambda_s$ 和至多 $C m^2$ 项，右边对 $i,j$ 的和至多 $m^{1+\epsilon'}\Lambda_s$。这证明 (1) 次式。

行和估计只控制 $E_s\sum_j Z_{ij}$，并没有给 $\sum_j Z_{ij}$ 的逐样本上界。因此 (4) 需要在行和与方向高矩之间用 Hölder。若只在方向高矩的估计中节省一个正幂，还须扣除行和从一次矩提高到 $r'$ 阶时的损失。
